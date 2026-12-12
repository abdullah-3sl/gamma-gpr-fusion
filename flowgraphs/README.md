# GNU Radio 3.10 Flowgraphs

Three flowgraphs share the same embedded Python GPR block:
1. **Hardware flowgraph:** UHD USRP Source/Sink (2 TX / 2 RX) with message-driven frequency tuning.
2. **Emulator flowgraph:** Replaces UHD blocks with Throttle + B210 emulator for offline regression.
3. **Replay & 3D mapping flowgraph:** Plays recorded/public traces through the pipeline and renders C-scan views.

Keep `.grc` exports and parameter snapshots alongside a short note on UHD/GNU Radio versions and gain settings.
