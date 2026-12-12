# Checklist: lua-performance

Tick every item before calling the work done.

- [ ] Profile with LuaJIT profiler and os.clock before changing code
- [ ] Use local variables and avoid creating garbage in loops
- [ ] Change one thing and measure again
