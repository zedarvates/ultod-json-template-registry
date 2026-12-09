# WDOX Binary Bundle Format (v1)

Zero-dependency, license-free compact binary container for shipping declarative JSON templates as a single indexed file (~50% smaller, single disk read, direct UTF-8 byte deserialization).

## Layout (Little-Endian)

1. `magic`: 4 ASCII bytes `"WDOX"`
2. `version`: `uint32` (`1`)
3. `source_max_mtime_utc`: `int64` (Unix seconds of newest source `.json`, enabling automatic dev fallback when any `.json` on disk is newer)
4. `family_count`: `int32`
5. Repeated `family_count` times:
   - `family_name`: 7-bit length-prefixed UTF-8 string
   - `entry_count`: `int32`
   - Repeated `entry_count` times:
     - `ref`: 7-bit length-prefixed UTF-8 string (`"<id>@<version>"`)
     - `dep_count`: `int32`
     - `deps`: `dep_count` length-prefixed UTF-8 strings
     - `spec_utf8_len`: `int32`
     - `spec_utf8`: minified UTF-8 JSON bytes of `spec` (envelope and whitespace stripped)

## Why WDOX

- **Zero external dependencies**: implementable in ~100 lines in C#, Zig, Rust, Python, or C++ with no third-party license constraints.
- **Fast startup**: 1 file open + direct `ReadOnlySpan<byte>` / slice parsing instead of hundreds of individual JSON reads.
- **Safe dev loop**: if any local `.json` is newer than `source_max_mtime_utc`, consumers transparently fall back to raw `.json` files.
