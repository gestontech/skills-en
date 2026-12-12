# Checklist: fsharp-performance

Tick every item before calling the work done.

- [ ] Profile with dotnet-trace and BenchmarkDotNet before changing code
- [ ] Avoid needless allocations and inline hot functions
- [ ] Change one thing and measure again
