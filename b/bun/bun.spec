# 1.4.0 is the first release written in Rust (1.3.14 was the last in Zig).
# git_commit is the bun-v1.5.0 tag peel, used as GIT_SHA for `bun --revision`;
# it is not part of the RPM version.
%define git_commit 9749a871ac9f4fec0bc51eea60116890314e5e37
%define git_short 9749a871
# The WebKit revision Source1 was made from. The pin in webkit.ts names the
# autobuild release "autobuild-<commit>"; the commit is what gets checked out.
# Checked against scripts/build/deps/webkit.ts in %%prep, so a version bump
# cannot leave the engine behind.
%define webkit_commit 98ba5155977261a0fdb17431816ab17b7fff031b
# The SQLite amalgamation in Bun's tree. Used for both the bundled() Provides
# and the %%check that asserts it against sqlite_version(), so the two cannot
# drift apart on a version bump.
%define bundled_sqlite 3.54.1
# The LLVM release selected through ALT's llvm-alt-tool-wrapper via
# ALTWRAP_LLVM_VERSION in %%build. Upstream pins 23.1 and scripts/build/tools.ts
# version-checks the clang C driver and ld.lld against it; ALT's llvm23.1 is
# that same major, and rustc here is built against it too, as the clang/rustc
# major check in scripts/build/config.ts requires.
%define llvm_version 23.1
# Building Bun requires an existing Bun: 24 of the build's code-generation
# steps use Bun.build and Bun.Transpiler, for which Node.js has no equivalent,
# and Bun's own bundler is what emits the JavaScript builtins with
# JavaScriptCore private-name intrinsics. The bun-bootstrap package supplies
# that first Bun; once bun is in the distribution it builds with itself and no
# foreign binary is involved. The self-hosted path is the default; enabling the
# bootstrap switch falls back to bun-bootstrap.
%def_without bootstrap
# Bun pins a Rust nightly, but every unstable feature it uses is present in the
# distribution compiler; only the nightly gate is missing. Build with the
# distribution compiler and open the gate, which is what rustc's own bootstrap
# does.
%def_without rust_nightly

Name: bun
Version: 1.5.0
Release: alt1

Summary: Fast all-in-one JavaScript runtime and toolkit
# Bun itself is MIT, but it is one statically linked executable and everything
# in the Provides: bundled() list below ends up inside it, so the tag covers
# the whole binary. The notable ones are JavaScriptCore and tinycc (LGPL-2.1)
# and the Servo CSS crates lol-html builds on (MPL-2.0); blessing comes from
# the SQLite amalgamation, Unicode-3.0 from unicode-ident, BSD-3-Clause from
# lol-html and lsquic, Apache-2.0 from uSockets. The codec and protocol
# libraries of the 1.4 series survive only as Rust ports in Bun's own tree
# (src/zstd, src/brotli, src/jpeg and the rest): their origin licenses -
# MIT for brotli and ls-hpack, BSD-2/3-Clause for libspng, libwebp and
# libjpeg-turbo, zlib for zlib-ng, BSD for zstd - are all already carried by
# the tag. See LICENSE.md, which upstream keeps current.
#
# LGPL-2.1 section 6 is satisfied by shipping the engine's source: WebKit is
# Source1 and is part of the src.rpm.
License: Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND LGPL-2.1-or-later AND MIT AND MPL-2.0 AND Unicode-3.0 AND Zlib AND blessing
Group: Development/Other
Url: https://bun.sh/
Vcs: https://github.com/oven-sh/%name
Packager: Nazarov Denis <nenderus@altlinux.org>

# https://github.com/oven-sh/%name/archive/%name-v%version/%name-%name-v%version.tar.gz
Source: %name-%name-v%version.tar
# The JavaScriptCore half of WebKit, the oven-sh/WebKit fork at the revision
# bun pins; not fetched by bun's dependency machinery, which expects a manual
# checkout. Since 1.5.0 the pin names an autobuild release; Source1 is made
# from the commit its name carries.
# https://github.com/oven-sh/WebKit/archive/%webkit_commit/WebKit-%webkit_commit.tar.gz
Source1: WebKit-%webkit_commit.tar
# The C and C++ dependencies Bun downloads while building, in the
# content-addressed layout scripts/build/download.ts reads.
Source2: %name-prefetch-%version.tar
# Rust crates, from cargo vendor.
Source3: %name-vendor-%version.tar
# npm packages the code generators need.
Source4: %name-node-modules-%version.tar
# The generators for the sources above. They are run by the maintainer on a
# version bump, not by the package; kept here so the generated sources can be
# reproduced from what the package ships.
Source5: bun_prefetch
Source6: bun-deps.mjs
Source7: bun_webkit
# Bun's build installs the pinned Rust nightly with rustup, downloads its
# crates and, since 1.4.3, builds the standard library from source with
# dependencies of its own. None of that is possible in a build environment:
# serve the downloads from the prefetch cache and the std crates from the
# vendor directory, and use the Rust that the distribution ships.
Patch0: bun-offline-build.patch
# Two allow() attributes name a lint that is newer than the released compiler,
# and the workspace denies warnings, so the unknown lint is fatal. Allowing
# unknown_lints alongside it is correct on both compilers.
Patch1: bun-unknown-lint.patch
# Emit debug information debugedit can read, so rpm can build a debuginfo
# package: DWARF 5 from rustc, as clang and the standard library already emit,
# and without the DWARF 5 accelerator table, which debugedit does not know.
Patch2: bun-uniform-dwarf.patch
# Do not let WebKit put types in their own units. The linker keeps one copy of
# each and drops the rest, leaving .debug_str_offsets entries no unit refers to
# any more, and debugedit asserts on the first of those.
Patch3: bun-webkit-no-type-units.patch
# One struct derives Default over std::sync::Once, whose Default impl is newer
# than the released compiler; spell the impl out with Once::new() instead.
Patch4: bun-once-default.patch
# The custom-allocator Vec methods (drain/splice/extract_if) need
# AllocatorNightly of the allocator - upstream names it core::alloc::, this
# std has it in alloc::alloc::, so the impl's path changes - and the calling
# crates need the allocator_ext gate spelled (stabilized on the pinned
# nightly, which omits it).
Patch5: bun-allocator-nightly.patch
# The `which` helper returns a borrow of its buffer from inside a loop that
# borrows the buffer every iteration: Polonius accepts the shape, NLL does
# not. Same code, restructured so the loop ends before the borrow escapes.
Patch6: bun-which-nll.patch
# ZigHashMap::entry returns a found entry's &mut V out of its probe loop -
# the same Polonius-accepted, NLL-rejected shape. The match is read
# immutably, the index leaves the loop, the reference is derived after it.
Patch7: bun-zig-hash-map-nll.patch
# The getdents64 iterator refills its buffer and yields entries borrowed from
# it inside one loop; the same NLL limitation. Refill once per call and
# recurse for the skip.
Patch8: bun-readdir-nll.patch
# Reflected::COUNT asserts through type_info::Type::of, whose const evaluation
# panics in the released compiler's const evaluator for any struct; the same
# reflection through type_info::of evaluates fine.
Patch9: bun-type-info-count.patch
# Members::get_or_put_hashed yields an entry's &mut out of a variant-matching
# loop whose sibling arms transition the variant; owned-probe helpers keep the
# transitions out of the yielded borrow's region.
Patch10: bun-scope-nll.patch
# Two more get-or-insert sites of the same shape: RuntimeReachability::units_of
# and the workspace package.json cache's get_or_insert.
Patch11: bun-get-or-insert-nll.patch
# The code-coverage find_or_insert - the same get-or-insert shape.
Patch12: bun-sourcemap-nll.patch
# extern "C" fn items implement the Fn traits only on the pinned nightly; the
# two with_open_ssl call sites wrap the functions in closures.
Patch13: bun-uws-fnitem.patch
# Same for lsquic_engine_conn_count passed to map_or.
Patch14: bun-lsquic-fnitem.patch
# Two more extern "C" fn items handed to unwrap_or_else/is_some_and.
Patch15: bun-fnitems-closures.patch
# The fatal-fallback calls core::intrinsics::abort_immediate, the nightly's
# name for the immediate trap; the released compiler gates that behind a
# library feature, and the stable std::process::abort serves the same purpose.
Patch16: bun-abort-immediate.patch
# The custom-allocator Vec iteration react_compiler reads is unstable on the
# released compiler; spell the allocator_ext gate the pinned nightly omits.
Patch17: bun-react-compiler-gate.patch

BuildRequires: rust-cargo
# The C/C++ toolchain and the linker the ALT wrapper selects (ALTWRAP_LLVM_VERSION
# in %%build). scripts/build/tools.ts enforces the version for the C compiler
# and the linker.
BuildRequires: clang%llvm_version
BuildRequires: gcc-c++
# The final executable links libstdc++ and libatomic statically
# (-static-libstdc++ -static-libgcc -l:libatomic.a).
BuildRequires: libstdc++-devel-static
BuildRequires: libatomic-devel-static
# Bun patches several of its vendored C dependencies with `git apply`.
BuildRequires: git-core
BuildRequires: lld%llvm_version
BuildRequires: llvm%llvm_version
BuildRequires: ninja-build
BuildRequires: perl
# JavaScriptCore's create_hash_table - the LUT generator bun's own graph runs
# under perl since the cmake era ended - loads bigint.
BuildRequires: perl-bignum
BuildRequires: pkg-config
BuildRequires: python3
# Not a floor upstream states - upstream pins a nightly - but the oldest
# release this was actually built with. An older compiler fails deep in the
# workspace instead of here.
BuildRequires: rustc >= 1.99
# The build compiles the standard library from source (-Zbuild-std) in every
# configuration; rust-src is the sysroot's std tree and its Cargo.lock is what
# bun_prefetch vendors the std crates against.
BuildRequires: rust-src
BuildRequires: unzip
BuildRequires: zstd
# JavaScriptCore's generated bindings and tables run under bun, python and
# perl; the engine itself compiles in bun's own ninja graph. The system's ICU
# is the one library still linked at runtime: with a local WebKit and no
# BUN_ICU_ROOT, bun links the system's libicu in place of src/icu.
BuildRequires: libicu-devel
# Bun is a single statically linked executable and everything still listed here
# ends up inside it. Most are pinned to exact commits and several are upstream
# forks (boringssl, tinycc, lol-html, lsquic) and the JavaScript engine is a
# fork of WebKit, so none of them can be unbundled. Everything the 1.4 series
# still downloaded as a C dependency - c-ares, libarchive, libdeflate,
# libjpeg-turbo, libspng, libwebp, llhttp, ls-hpack, mimalloc, picohttpparser,
# zlib-ng, zstd and the rest - 1.5.0 replaced with Rust ports compiled from
# Bun's own tree, which the License tag and LICENSE.md cover. Unversioned
# because upstream pins commits rather than releases.
Provides: bundled(bcrypt) = 0.19.0
Provides: bundled(boringssl)
Provides: bundled(highway)
Provides: bundled(lol-html)
Provides: bundled(ls-qpack)
Provides: bundled(lsquic)
Provides: bundled(rust-argon2)
# bun:sqlite and node:sqlite are built against the SQLite amalgamation in Bun's
# own tree. Unbundling is not possible even in principle: the alternative Bun
# offers (LAZY_LOAD_SQLITE) is a macOS-only path that dlopens a hardcoded
# "libsqlite3.dylib" (src/jsc/bindings/sqlite/lazy_sqlite3.h), so on Linux
# there is no configuration that links or loads the system library.
Provides: bundled(sqlite3) = %bundled_sqlite
Provides: bundled(tinycc)
Provides: bundled(usockets)
Provides: bundled(uwebsockets)
Provides: bundled(webkit)
# Upstream supports linux-x64 and linux-arm64 only, and Bun can only be built
# where an upstream bootstrap binary is published for the same architecture.
ExclusiveArch: x86_64 aarch64
%if_with bootstrap
BuildRequires: %name-bootstrap
%else
BuildRequires: %name
%endif

%description
Bun is an all-in-one JavaScript runtime and toolkit with a bundler, test
runner, and Node.js-compatible package manager.

%prep
%setup -n %name-%name-v%version
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1
%patch9 -p1
%patch10 -p1
%patch11 -p1
%patch12 -p1
%patch13 -p1
%patch14 -p1
%patch15 -p1
%patch16 -p1
%patch17 -p1

# The WebKit source must be the revision bun is written against: its
# JavaScriptCore C++ API is private and unversioned.
grep -q "WEBKIT_VERSION = \"autobuild-%webkit_commit\"" scripts/build/deps/webkit.ts || {
    echo "scripts/build/deps/webkit.ts does not pin autobuild-%webkit_commit" >&2
    exit 1
}

# JavaScriptCore. Bun's build expects a manual checkout here. The test suites
# and the website are excluded by the tar rule in .gear/rules, so the source
# package does not carry five times the code the build reads.
mkdir -p vendor/WebKit
tar -xf %SOURCE1 -C vendor/WebKit --strip-components=1
# Tools/WebKitBot is a Node.js service whose lockfile names packages with
# published CVEs; none of it is built or shipped.
rm -rf vendor/WebKit/Tools/WebKitBot

# The dependency downloads, the Rust crates and the npm packages for the code
# generators. The tar rules in .gear/rules pack each committed directory with
# the leading path the build expects.
tar -xf %SOURCE2
tar -xf %SOURCE3
tar -xf %SOURCE4

# The build runs node_modules/.bin/esbuild (scripts/build/configure.ts), and
# bun links that name straight at the prebuilt binary for the architecture the
# install ran on, so it is the one thing in that archive that cannot serve both
# architectures. Point it at esbuild's own launcher instead - the node script
# npm links here, which picks the platform package at run time. The archive
# carries that package for every architecture this builds for; everything else
# in it already chooses at run time.
find . -path '*/node_modules/.bin/esbuild' -exec ln -sf ../esbuild/bin/esbuild {} \;
# That launcher is a Node script, and the build deliberately has no Node: run it
# with Bun instead, which executes Node programs as they are.
find . -path '*/node_modules/esbuild/bin/esbuild' -exec \
    sed -i '1s|^#!.*|#!/usr/bin/env %name|' {} +

# lol-html and rust-argon2 are both downloads and Rust path dependencies of the
# workspace, so they have to be unpacked before cargo can read the manifest.
# rust-argon2 was a crates.io dep in the snapshot; 1.4.0 vendors it to apply
# patches/rust-argon2/legacy-low-memory.patch (Bun.password still verifies
# argon2 hashes with memoryCost below 8).
mkdir -p vendor/lolhtml vendor/rust-argon2
tar -xzf "prefetch/by-url/$(grep -F 'oven-sh/lol-html' prefetch/manifest.sha256 | cut -d' ' -f1)" \
    -C vendor/lolhtml --strip-components=1
tar -xzf "prefetch/by-url/$(grep -F 'sru-systems/rust-argon2' prefetch/manifest.sha256 | cut -d' ' -f1)" \
    -C vendor/rust-argon2 --strip-components=1
patch -p1 -d vendor/rust-argon2 < patches/rust-argon2/legacy-low-memory.patch

# Point cargo at the vendored crates. This has to go in CARGO_HOME rather than
# .cargo/config.toml, which Bun's build regenerates on every configure.
mkdir -p .cargo-home
cat >.cargo-home/config.toml <<EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "$PWD/cargo-vendor"
EOF

# The pinned-nightly rust-toolchain.toml stays in place: since 1.4.3 it is an
# input of the ninja plan, and the distribution cargo/rustc are not rustup
# proxies, so the nightly pin it carries is simply ignored. The unstable
# feature gate below is what the nightly would have provided.

# ALT's rust-src prunes library/coretests ("Remove development files"), but
# the standard library workspace lists it as a member, so cargo cannot load
# that workspace at all - and since 1.4.3 the build resolves -Zbuild-std in
# every configuration, which loads it. Rebuild the sysroot as a shadow: a
# directory tree that symlinks the installed toolchain everywhere except the
# std sources, copies those (only the pruned member is added, nothing is
# rewritten; a plain copy because the build directory can sit on a different
# filesystem than the toolchain), and carries a stub coretests - an empty
# crate is enough, -Zbuild-std compiles core, alloc, std, proc_macro and
# panic_abort, never the workspace's test crates. A rustc wrapper answers the one query cargo
# resolves the std sources from - `rustc --print sysroot` - with the shadow;
# everything else passes through to the real compiler.
shadow=%name-rust-sysroot
real=%(rustc --print sysroot)
mkdir -p $shadow/bin $shadow/lib/rustlib
for entry in $real/bin/*; do
    case ${entry##*/} in rustc) ;; *) ln -s "$entry" $shadow/bin/ ;; esac
done
for entry in $real/lib/*; do
    case ${entry##*/} in rustlib) ;; *) ln -s "$entry" $shadow/lib/ ;; esac
done
for entry in $real/lib/rustlib/*; do
    case ${entry##*/} in src) ;; *) ln -s "$entry" $shadow/lib/rustlib/ ;; esac
done
mkdir $shadow/lib/rustlib/src $shadow/lib/rustlib/src/rust
cp -a $real/lib/rustlib/src/rust/library $shadow/lib/rustlib/src/rust/library
for entry in $real/lib/rustlib/src/rust/*; do
    case ${entry##*/} in library) ;; *) ln -s "$entry" $shadow/lib/rustlib/src/rust/ ;; esac
done
mkdir -p $shadow/lib/rustlib/src/rust/library/coretests/src
# The stub has to agree with the workspace's Cargo.lock, which lists the real
# coretests with its dependencies - cargo metadata runs --locked on that
# workspace, and a manifest that would change the lock is fatal. The real
# crate's rand/rand_xorshift are dev-dependencies with default-features off
# (that is exactly why the lock's rand entry carries no rand_chacha), so the
# stub mirrors that shape, with the versions taken from the lock itself, so a
# rustc bump does not stale it. The crates are vendored (see bun_prefetch);
# the crate itself is never built, -Zbuild-std compiles core, alloc, std,
# proc_macro and panic_abort only.
cat >$shadow/lib/rustlib/src/rust/library/coretests/Cargo.toml <<EOF
[package]
name = "coretests"
version = "0.0.0"
edition = "2021"

[lib]
test = false
bench = false

[dev-dependencies]
$(python3 - "$shadow/lib/rustlib/src/rust/library/Cargo.lock" <<'PYEOF'
import sys, tomllib
with open(sys.argv[1], "rb") as f:
    data = tomllib.load(f)
pkgs = {p["name"]: p for p in data["package"]}
for dep in sorted(pkgs["coretests"].get("dependencies", [])):
    name = dep["name"] if isinstance(dep, dict) else dep
    print(f'{name} = {{ version = "{pkgs[name]["version"]}", default-features = false }}')
PYEOF
)
EOF
: >$shadow/lib/rustlib/src/rust/library/coretests/src/lib.rs
# core gained the top-level `type_info::of` - a const TypeId constructor
# without the 'static bound - after rustc 1.99.0 branched, and bun's
# collections call it. When the installed rustc predates it, add the same
# wrapper the nightly carries to the shadow copy of core: the const
# type_id::<T> it wraps is right there in the module. The library workspace
# compiles entirely from this shadow (build-std), so the addition is
# consistent for every unit; the compiler binary does not care - no lang
# item changes. rustc 1.100 has `of` natively, so the backport is appended
# only when the module lacks it - unconditionally it would be a redefinition.
ti=$shadow/lib/rustlib/src/rust/library/core/src/mem/type_info.rs
rm "$ti"
{
    cat "$real/lib/rustlib/src/rust/library/core/src/mem/type_info.rs"
    if ! grep -q 'pub const fn of<T: ?Sized>() -> TypeId' \
        "$real/lib/rustlib/src/rust/library/core/src/mem/type_info.rs"
    then
        cat <<'EOF'

// ALT: backport of rust-lang/rust additions after 1.99.0; see the spec.
#[unstable(feature = "type_info", issue = "146922")]
#[rustc_const_unstable(feature = "type_info", issue = "146922")]
pub const fn of<T: ?Sized>() -> TypeId {
    const { type_id::<T>() }
}
EOF
    fi
} > "$ti"
cat >$shadow/bin/rustc <<EOF
#!/bin/bash
# The std sources for -Zbuild-std live in this shadow sysroot, not where the
# distribution rustc was installed; see the comment above. Cargo learns the
# sysroot from rustc output, and not only via a bare --print sysroot: its
# probe also runs \`rustc - ... --print=sysroot --print=file-names ...\`, so
# any invocation that asks for a sysroot print gets its output rewritten
# from the installed path to the shadow.
rewrite=0
for arg in "\$@"; do
    case \$arg in
        --print=sysroot | --print) rewrite=1 ;;
    esac
done
if [ "\$rewrite" = 1 ]; then
    $real/bin/rustc "\$@" | sed "s|$real|$PWD/$shadow|g"
    exit \${PIPESTATUS[0]}
fi
# A compilation gets one more flag - sometimes. The nightly upstream pins has
# the \`optimize\` attribute stabilized, and crates of this workspace write
# #[optimize(size)] with no feature gate; the released compiler still gates it
# behind optimize_attribute, and a gate a crate does not use is itself an
# error. %prep marked every crate whose sources carry the attribute, so the
# gate is injected only where it is used: the attribute in the file itself,
# or the crate-root marker of a lib.rs whose submodules carry it.
inject=0
for arg in "\$@"; do
    case \$arg in
        *.rs) [ -f "\$arg" ] || continue ;;
        *) continue ;;
    esac
    if grep -q '#\[optimize' "\$arg" 2>/dev/null; then
        inject=1
        break
    fi
    case \${arg##*/} in
        lib.rs)
            d=\${arg%%/*}
            while [ "\$d" != / ] && [ ! -f "\$d/Cargo.toml" ]; do d=\${d%%/*}; done
            [ -e "\$d/.alt-optimize-gate" ] && inject=1
        ;;
    esac
    [ "\$inject" = 1 ] && break
done
if [ "\$inject" = 1 ]; then
    exec $real/bin/rustc -Zcrate-attr='feature(optimize_attribute)' "\$@"
fi
exec $real/bin/rustc "\$@"
EOF
chmod +x $shadow/bin/rustc
# The gate markers the rustc wrapper above reads, at crate roots: for every
# source file that uses #[optimize(...)], the workspace member (or standard
# library crate, for the -Zbuild-std copy above) that owns it. Build scripts
# live next to their crate's lib.rs but compile as separate crates, which is
# why the wrapper only follows markers for lib.rs and reads the file itself
# otherwise.
for f in $(
    grep -rl --include='*.rs' '#\[optimize' src/ "$shadow/lib/rustlib/src/rust/library/"
); do
    d=${f%%/*}
    while [ "$d" != / ] && [ ! -f "$d/Cargo.toml" ]; do d=${d%%/*}; done
    [ -f "$d/Cargo.toml" ] && : >"$d/.alt-optimize-gate"
done

%build
# ALT's unversioned clang, clang++, ld.lld and llvm-ar are all the
# llvm-alt-tool-wrapper; ALTWRAP_LLVM_VERSION selects the release required
# above. Bun resolves its own toolchain (scripts/build/tools.ts) and never
# reads CC, CXX, AR or RANLIB - those are for the cc crate in the Rust
# workspace.
export ALTWRAP_LLVM_VERSION=%llvm_version
export CC=clang
export CXX=clang++
export AR=llvm-ar
export RANLIB=llvm-ranlib
export GIT_SHA="%git_commit"
export CARGO_HOME="$PWD/.cargo-home"
export CARGO_NET_OFFLINE=true
# rustc resolves to the shadow-sysroot wrapper %prep wrote, so cargo's
# build-std reads the repaired std sources; see the comment there.
export PATH="$PWD/%name-rust-sysroot/bin:$PATH"
%if_without rust_nightly
export RUSTC_BOOTSTRAP=1
%endif
# Serve every dependency download from the prepared cache.
export BUN_BUILD_PREFETCH_DIR="$PWD/prefetch"
export BUN_WEBKIT_PATH="$PWD/vendor/WebKit"
%if_with bootstrap
export PATH="%_libexecdir/%name-bootstrap/bin:$PATH"
%endif

# The build driver runs on Bun (it is a TypeScript program; running it under
# bun is upstream's documented alternative to Node 25+). The bootstrap Bun, if
# used, is reached here and by the code generators alike.
#
# --canary=off  otherwise the version is reported as a canary build.
# --lto=off     cross-language LTO needs rustc's own LLVM tools, which the
#               distribution compiler does not ship; it is off by default
#               outside upstream CI anyway.
# --baseline    on x86_64 this targets Nehalem (x86-64-v2); the default needs
#               AVX2. Not passed on aarch64, which has a single target.
build_args=(--profile=release
            --build-dir=build/release
            --cache-dir="$PWD/build/cache"
            --canary=off
            --lto=off
            --webkit=local)
%ifarch x86_64
build_args+=(--baseline=on)
%endif

%name scripts/build.ts "${build_args[@]}"

%install
# bun-profile, not bun: a release build links bun-profile and then strips it
# into bun with --strip-all --strip-debug. Installing the stripped one leaves
# rpm nothing to extract, so no debuginfo package is built and the result is
# still flagged unstripped. bun-profile is the same binary before that step.
%__install -Dpm 0755 build/release/bun-profile %buildroot%_bindir/%name
# Bun dispatches on argv[0]: invoked as bunx it runs `bun x`, the package
# runner (src/runtime/cli/mod.rs). Upstream's installer makes the same link.
%__ln_s %name %buildroot%_bindir/%{name}x

%check
%buildroot%_bindir/%name --version
# Anchored on the release form. A canary reports <ver>-canary.<stamp>+<sha>,
# which a bare substring match for the short sha would have accepted.
%buildroot%_bindir/%name --revision | grep -E "^%version\+%git_short"
%buildroot%_bindir/%name -e 'if (6 * 7 !== 42) process.exit(1)'
# The bundler and the package manager are the reason this package exists.
%buildroot%_bindir/%name build --help >/dev/null
%buildroot%_bindir/%name install --help >/dev/null

# The native surfaces this package makes bundled() claims about. --help exiting
# 0 proves nothing about any of them, and all three are statically linked, so
# nothing else in the build would notice if they broke.
#
# bun:sqlite, against the version the Provides advertises. `require`, not
# `import`: 1.5.0's `-e` declares `bun:sqlite`'s import binding twice and
# refuses the script.
%buildroot%_bindir/%name -e 'const{Database}=require("bun:sqlite");const v=new Database(":memory:").query("select sqlite_version() v").get().v;if(v!=="%bundled_sqlite")throw new Error("bundled(sqlite3) says %bundled_sqlite, runtime says "+v)'
# bun:ffi, dlopening a library built here rather than a system one, so the test
# fails on a broken FFI rather than on a missing dependency.
cat > _ffi_check.c <<'EOF'
long long ffi_smoke(long long a, long long b) { return a * b + 1; }
EOF
gcc -shared -fPIC -o _ffi_check.so _ffi_check.c
%buildroot%_bindir/%name -e 'const{dlopen,FFIType}=require("bun:ffi");const{symbols:{ffi_smoke:f}}=dlopen("./_ffi_check.so",{ffi_smoke:{args:[FFIType.i64,FFIType.i64],returns:FFIType.i64}});const r=f(6n,7n);if(r!==43n)throw new Error("bun:ffi returned "+r)'
# bundled(tinycc): cc() compiles at run time with the vendored tcc. No
# #include, so this does not depend on the buildroot's libc headers.
cat > _tcc_check.c <<'EOF'
int tcc_smoke(int x) { return x * 2 + 2; }
EOF
%buildroot%_bindir/%name -e 'const{cc}=require("bun:ffi");const{symbols:{tcc_smoke:g}}=cc({source:"./_tcc_check.c",symbols:{tcc_smoke:{args:["int"],returns:"int"}}});const r=g(20);if(r!==42)throw new Error("bundled(tinycc) returned "+r)'

# The compression and image codecs are Rust ports compiled from Bun's own
# tree since 1.5.0 (see the License comment). No shared-library assertion is
# possible any more - they are statically linked Rust code - so the round
# trips below are what exercises each of them through the binary.
%buildroot%_bindir/%name -e 'const c=Bun.zstdCompressSync(Buffer.from("z".repeat(4096)));if(Bun.zstdDecompressSync(c).length!==4096)throw new Error("zstd round trip failed")'
%buildroot%_bindir/%name -e 'const z=require("node:zlib");const c=z.brotliCompressSync(Buffer.from("b".repeat(4096)));if(z.brotliDecompressSync(c).length!==4096)throw new Error("brotli round trip failed")'
%buildroot%_bindir/%name -e 'const b=Buffer.from("d".repeat(4096));for(const[c,d]of[[Bun.gzipSync,Bun.gunzipSync],[Bun.deflateSync,Bun.inflateSync]])if(d(c(b)).length!==4096)throw new Error("deflate round trip failed")'
# The three image codecs, chained so that one seed exercises all of them:
# png decodes, jpeg re-encodes and decodes, webp likewise, and png encodes at
# the end.
cat > _img_check.mjs <<'EOF'
const seed = Buffer.from(
  "iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAYAAADED76LAAAAXklEQVR42hXKMQHAMAgAsEqp" +
  "FKQgBSlIQQpOtvTIl3NOfZcgKZphOecKBEnRDHtfCIEgKZph44UUCJKiGTZfKIEgKZph64UW" +
  "CJKiGbZfGIEgKZph54UVCJKiGXbr+wH6kZfBPhkbiwAAAABJRU5ErkJggg==", "base64");
let bytes = seed;
for (const fmt of ["jpeg", "webp", "png"]) {
  bytes = await new Bun.Image(bytes)[fmt]().bytes();
  const m = await new Bun.Image(bytes).metadata();
  if (m.width !== 8 || m.height !== 8) {
    throw new Error(`${fmt}: got ${m.width}x${m.height}, expected 8x8`);
  }
  if (m.format !== fmt) throw new Error(`${fmt}: sniffed as ${m.format}`);
}
EOF
%buildroot%_bindir/%name run _img_check.mjs

%files
%doc CODE_OF_CONDUCT.md CONTRIBUTING.md LICENSE.md README.md REVIEW.md SECURITY.md
%_bindir/%name
%_bindir/%{name}x

%changelog
* Fri Dec 19 2026 Nazarov Denis <nenderus@altlinux.org> 1.5.0-alt1
- Update to 1.5.0 (WebKit autobuild-98ba5155, Node.js 26.12.1 headers,
  bundled sqlite unchanged at 3.54.1; prefetch cache regenerated)
- 1.5.0 replaces the vendored C dependencies (zstd, brotli, libdeflate,
  libspng, libjpeg-turbo, libwebp, c-ares, libarchive, llhttp, ls-hpack,
  mimalloc, picohttpparser, zlib-ng, uv and the rest) with Rust ports built
  from Bun's own tree: drop bun-system-libs.patch and the distribution
  library BuildRequires, rework the codec checks in %%check
- Drop bun-allocator-ext.patch: upstream adopted the allocator_ext feature
  gates that the patch used to spell for the distribution rustc
- WebKit compiles in bun's own ninja graph now (no cmake, no ruby, no
  JSON::PP); rework bun-webkit-no-type-units.patch for the new flag site;
  create_hash_table still wants perl-bignum
- Rework bun-offline-build.patch for the 1.5.0 build driver: --offline in
  the new rust.ts, stamp-only bun_install edge in the new codegen.ts
- The nightly upstream pins has the optimize attribute stabilized; open the
  optimize_attribute gate for the released compiler through -Zcrate-attr in
  the rustc sysroot wrapper, not a patch per crate
- Fix the AllocatorNightly impl path in bun-allocator-nightly.patch: this
  std has the trait in alloc::alloc, not core::alloc; spell the
  allocator_ext gates in bundler, js_parser and js_parser_jsc, whose
  drain/splice calls need it
- Rework which() in bun-which-nll.patch and ZigHashMap::entry() in
  bun-zig-hash-map-nll.patch: the probes hand back owned values (a length, a
  slot index) instead of references escaping a loop - Polonius accepts a
  reference escaping a looping call site, NLL does not
- Rework the getdents64 iterator in bun-readdir-nll.patch for the same
  reason: refill once per call, recurse to skip padding records
- Drop the Type::of kind-assert in Reflected::COUNT
  (bun-type-info-count.patch): its const evaluation panics in the released
  compiler's const evaluator; type_info::of evaluates fine
- Rework Members::get_or_put_hashed in bun-scope-nll.patch, the two
  get-or-insert sites in bun-get-or-insert-nll.patch and the code-coverage
  find_or_insert in bun-sourcemap-nll.patch: owned-probe helpers keep the
  miss paths out of the yielded borrow's region
- Wrap the two extern "C" fn items passed to with_open_ssl in closures
  (bun-uws-fnitem.patch): custom-ABI fn items implement Fn on the pinned
  nightly only
- Same for lsquic_engine_conn_count passed to map_or
  (bun-lsquic-fnitem.patch)
- Same for JSMock__getCurrentUnixTimeMs and ExpectDeferred__isHandled
  (bun-fnitems-closures.patch)
- Call std::process::abort() in bun-abort-immediate.patch: the fatal fallback
  used the nightly's core::intrinsics name, an unstable library feature here
- Spell the allocator_ext gate in react_compiler
  (bun-react-compiler-gate.patch): the pinned nightly has the feature
  stabilized and omits it
- The %%check one-liners use require() for bun:* builtins: 1.5.0's -e
  double-declares the import bindings and refuses the scripts

* Fri Nov 20 2026 Nazarov Denis <nenderus@altlinux.org> 1.4.5-alt1
- Update to 1.4.5 (bundled sqlite 3.54.1, new boringssl/c-ares/lsquic pins,
  Node.js 26.3.0 headers; prefetch cache regenerated)
- Drop bun-llvm-22.patch: sisyphus rustc (1.100) is built against LLVM 23.1,
  the major upstream pins; build with the distribution toolchain directly
- Carry the rustc 1.100 std workspace crates in cargo-vendor, needed by the
  offline -Zbuild-std
- Make the type_info::of backport conditional: rustc 1.100 has it natively
- Switch the allocator_api feature gates to allocator_ext (partially
  stabilized in rustc 1.100); see bun-allocator-ext.patch

* Thu Oct 22 2026 Nazarov Denis <nenderus@altlinux.org> 1.4.4-alt1
- Update to 1.4.4

* Sat Oct 10 2026 Nazarov Denis <nenderus@altlinux.org> 1.4.3-alt1
- Update to 1.4.3

* Thu Sep 24 2026 Nazarov Denis <nenderus@altlinux.org> 1.4.2-alt2
- Build with the bun package itself instead of bun-bootstrap

* Wed Sep 23 2026 Nazarov Denis <nenderus@altlinux.org> 1.4.2-alt1
- Initial build
