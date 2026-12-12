# Checklist: csharp-performance

Tick every item before calling the work done.

- [ ] Profile with dotnet-trace and BenchmarkDotNet before changing code
- [ ] Avoid boxing and needless allocations in hot paths
- [ ] Change one thing and measure again
