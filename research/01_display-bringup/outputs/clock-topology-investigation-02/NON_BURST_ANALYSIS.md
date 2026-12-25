# Non-burst control hypothesis

The controller code supports burst, non-burst sync-event and non-burst sync-pulse traffic encodings. An ordinary VIDEO flag without BURST/SYNC_PULSE selects sync-event in the accepted host; explicit SYNC_PULSE selects pulse. This is controller capability, not certification of this panel's acceptance.

Stock INX data directly specifies `dsi_video_mode`, `burst_mode`, h-sync-pulse=0. Consequently there is **no stock justification to copy non-burst mode**. It would depart from the known device-specific mode rather than restore it. Panel command success does not establish support for alternate video packetization.

Non-burst may change scheduling but does not create physical bandwidth, eliminate all packet overhead, or correct stale PHY/clock activation. It is a theoretical control only and is not the chosen next experiment. No traffic flags or panel commands were edited.
