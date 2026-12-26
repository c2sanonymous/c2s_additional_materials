"""
Provides two powerful timeout decorators for different application scenarios.

- @timeout_process: Based on multiprocessing, robust and reliable.
Suitable for CPU-intensive tasks, can truly terminate tasks and reclaim resources.
But requires function parameters and return values to be pickle-able.
- @timeout_thread: Based on threading, lightweight and convenient.
Suitable for scenarios where pickle issues need to be avoided. It doesn't kill background threads,
but lets the main thread "give up waiting". Suitable for one-time scripts or internal tools 
that are not sensitive to resource leaks.
"""

import multiprocessing
import threading
import cProfile
import functools
import os
import sys
import signal
import time
from queue import Empty
from .log import log_warning, log_info

multiprocessing.set_start_method('fork', force=True)
    
# --- Shared Components ---

class TimeoutException(Exception):
    """Exception raised when task execution times out."""
    pass


class ProcessResultMissingError(RuntimeError):
    """The worker exited without sending a result or an exception."""


# --- 1. Process-based Timeout Solution ---

def _worker_wrapper_process_pg(func, args, kwargs, result_queue):
    """
    (Internal function) Runs in an independent "sandbox" process to safely execute the target task.
    """
    try:
        os.setpgrp()
        result = func(*args, **kwargs)
        result_queue.put(('success', result))
    except Exception as e:
        # raise e
        result_queue.put(('error', e))


def _terminate_sandbox_process_group(
    sandbox_process: multiprocessing.Process,
    logger_name: str,
) -> None:
    sandbox_pid = sandbox_process.pid
    if sandbox_pid is None:
        log_warning(logger_name, "Sandbox process PID is None; cannot terminate its process group.")
        return

    try:
        process_group_id = os.getpgid(sandbox_pid)
    except ProcessLookupError:
        # The sandbox calls os.setpgrp(), making its PID the group ID inherited by workers.
        process_group_id = sandbox_pid

    try:
        os.killpg(process_group_id, signal.SIGTERM)
        log_info(logger_name, f"Sent SIGTERM to sandbox process group {process_group_id}.")
    except ProcessLookupError:
        log_info(logger_name, f"Sandbox process group {process_group_id} has already exited.")

profiler = cProfile.Profile()

def _dump_stats_and_exit(signum, frame):
    """Signal handler: Save profile and exit when receiving SIGTERM."""
    global profiler
    output_file = "profile.prof"
    
    profiler.disable()
    profiler.dump_stats(output_file)
    
    print("--- [Profiler] Profile file saved, subprocess exiting. ---")
    sys.exit(0)

def _worker_wrapper_process_pg_with_profile(func, args, kwargs, result_queue):
    global profiler
    
    signal.signal(signal.SIGTERM, _dump_stats_and_exit)
    
    os.setpgrp()
    profiler.enable()
    
    try:
        result = func(*args, **kwargs)
        result_queue.put(('success', result))
    except Exception as e:
        result_queue.put(('error', e))
    finally:
        profiler.disable()
        profiler.dump_stats("profile.prof")
        print("--- [Profiler] Profile file saved, subprocess exiting. ---")


def timeout_process(seconds: float, suppress_exceptions=False, logger_name: str = "", profile: bool = False):
    """
    A robust, process-based timeout decorator that can terminate entire process trees.
    A worker's timeout_seconds keyword can reduce the limit for a single invocation.
    Suitable for CPU-intensive tasks.
    """
    
    if os.name == 'nt':
        raise NotImplementedError("Timeout process is not supported on Windows.")
    
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            limit = min(seconds, kwargs.get('timeout_seconds', seconds))
            if limit <= 0:
                if suppress_exceptions:
                    return None
                raise TimeoutException(f"No time remaining for '{func.__name__}'.")
            deadline = time.monotonic() + limit
            result_queue = multiprocessing.Queue()
            
            sandbox_process = multiprocessing.Process(
                target=_worker_wrapper_process_pg_with_profile if profile else _worker_wrapper_process_pg, 
                args=(func, args, kwargs, result_queue)
            )
            sandbox_process.start()
            sandbox_process.join(timeout=max(0.0, deadline - time.monotonic()))
            
            if sandbox_process.is_alive():
                log_warning(logger_name, f"Function '{func.__name__}' [process] timed out ({limit}s), terminating the whole process group...")
                
                try:
                    pid = sandbox_process.pid
                    if pid is None:
                        log_warning(logger_name, "Sandbox process PID is None (may already ended), cannot terminate.")
                        if suppress_exceptions:
                            return None 
                        else:
                            raise TimeoutException(f"Function '{func.__name__}' did not complete within {limit} seconds and was forcibly terminated.")
                    else:
                        pgid = os.getpgid(pid)
                        if pgid == pid:
                            os.killpg(pgid, signal.SIGTERM)
                            log_info(logger_name, f"Sent SIGTERM to process group {pgid}.")
                        else:
                            # A short budget may expire before the worker calls setpgrp().
                            sandbox_process.terminate()
                except ProcessLookupError:
                    log_warning(logger_name, f"Process group not found, skipping SIGTERM.")
                
                sandbox_process.join(timeout=1)
                if suppress_exceptions:
                    return None
                else:
                    raise TimeoutException(f"Function '{func.__name__}' did not complete within {limit} seconds and was forcibly terminated.")

            try:
                # A terminated worker cannot send a result after it has exited.
                status, result = result_queue.get(timeout=0 if sandbox_process.exitcode else 1)
                if status == 'success':
                    return result
                else: # status == 'error'
                    _terminate_sandbox_process_group(sandbox_process, logger_name)
                    raise result
            except Empty:
                if suppress_exceptions:
                    return None
                else:
                    raise ProcessResultMissingError(
                        f"Task process exited without returning a result (exit code: {sandbox_process.exitcode})."
                    )

        return wrapper
    return decorator


# --- 2. Thread-based Timeout Solution ---

def _task_wrapper_thread(func, args, kwargs, result_container):
    """
    (Internal function) Executes task in a thread and puts result or exception into shared container.
    """
    try:
        result = func(*args, **kwargs)
        result_container.append(result)
    except Exception as e:
        result_container.append(e)

def timeout_thread(seconds: float, suppress_exceptions=False, logger_name: str=""):
    """
    A lightweight, thread-based timeout decorator.
    It doesn't kill background threads, but allows the main thread to give up waiting, and requires no pickle.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result_container = []
            
            thread = threading.Thread(
                target=_task_wrapper_thread, 
                args=(func, args, kwargs, result_container)
            )
            thread.daemon = True # Set as daemon thread to ensure main program can exit
            thread.start()
            thread.join(timeout=seconds)

            if thread.is_alive():
                log_warning(logger_name, f"Function '{func.__name__}' [thread] timed out ({seconds}s), main thread has given up waiting. Background thread is still running.")
                if suppress_exceptions:
                    return None
                else:
                    raise TimeoutException(f"Function '{func.__name__}' is still running in the background after {seconds} seconds, main thread has given up waiting.")

            if not result_container:
                return None

            final_result = result_container[0]
            if isinstance(final_result, Exception):
                raise final_result
            else:
                return final_result
        return wrapper
    return decorator
