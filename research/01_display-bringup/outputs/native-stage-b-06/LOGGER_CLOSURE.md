# Probe-07 host capture closure

Continuous kernel logging was confirmed by the pre-probe marker before any custom insertion. Full first-two-frame deferred output reached the host, including video_buffer_end(records72,dropped0,first_fault4).

After post-probe tablet evidence was archived, downloaded and SHA256-verified, and the later bounded FB inspection had been streamed directly to the host, only the identified WSL host SSH log-reader PID11 was terminated. Its command line was checked for the exact `journalctl -kf -o short-monotonic --no-pager` command immediately before termination. The reader completed SSH_EXIT0; the bounded independent health reader also completed SSH_EXIT0.

This closed observation processes only. No reboot, module unload/reload, clock manipulation, display write or further probe occurred. Raw log files were closed before final hashing and bundling.
