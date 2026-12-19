# Unsigned subtraction in calcAction for local 3D and 4D actions

In `inc/Operations.h` at 25f6f09 (lines 1207 and 1209), `cardinalities[0] - cardinalities[1]` wraps in uint64_t before conversion when links outnumber events (epsilon = 1).

For two layers of 2 and 3 events with all six cross links:

```cpp
const uint64_t h[5] = {5, 6, 0, 0, 0};
calcAction(h, 4, 1.0);
```

Expected -4/sqrt(6) = -1.63299316. The isolated function returned 3.01234e19.

Suggested fix for both local branches:

```cpp
const auto n = cardinalities[0], links = cardinalities[1];
const double delta = n >= links
    ? static_cast<double>(n - links)
    : -static_cast<double>(links - n);
```

Use delta for the leading difference. Across 5,185 inputs, results changed exactly in the 396 cases with more links than events and agreed with the signed reference. I tested the isolated function, not the full application.

[Reproducer and test log](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/89cd4dcb9fdd3c4f46273a7d4b00b3390f921ed4/cpp)
