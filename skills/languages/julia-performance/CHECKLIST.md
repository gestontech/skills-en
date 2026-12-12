# Checklist: julia-performance

Tick every item before calling the work done.

- [ ] Profile with @profile and BenchmarkTools before changing code
- [ ] Keep functions type-stable and avoid globals in hot loops
- [ ] Change one thing and measure again
