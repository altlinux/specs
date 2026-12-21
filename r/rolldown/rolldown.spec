%define _unpackaged_files_terminate_build 1

# no debuginfo for the native module
%add_debuginfo_skiplist %_libdir/rolldown/*.so

Name: rolldown
Version: 1.5.1
Release: alt1

Summary: Fast JavaScript bundler written in Rust
License: MIT
Group: Development/Tools
URL: https://rolldown.rs/
VCS: https://github.com/rolldown/rolldown

Source0: %name-%version.tar
Source1: %name-%version-vendor-rust.tar
Source2: %name-%version-vendor-node.tar
Patch: %name-%version-alt.patch
Patch1: %name-native-binding.patch
Patch2: %name-global-resolve.patch

Requires: node

BuildRequires(pre): rpm-macros-rust
BuildRequires(pre): rpm-macros-nodejs
BuildRequires: rpm-build-rust
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: node

%description
A tool that combines multiple source files and project dependencies into one
or more ready-to-use files (bundles) optimized for the browser.

%prep
%setup -a1 -a2
%patch -p1
# load the native module from the package directory on every architecture
# (upstream loader only knows platform-specific .node names)
%patch1 -p1
# resolve bare imports in configs from the global node_modules
# (Node's ESM resolver ignores global paths)
%patch2 -p1
%rust_prep
cat >> .cargo/config.toml <<'CARGO_GIT_SOURCE'
[source."git+https://github.com/napi-rs/parking_lot?rev=eb33ab62f79d27d1c7880b60e06187be1cbd21f4"]
git = "https://github.com/napi-rs/parking_lot"
rev = "eb33ab62f79d27d1c7880b60e06187be1cbd21f4"
replace-with = "vendored-sources"
CARGO_GIT_SOURCE

%build
export CARGO_PROFILE_RELEASE_DEBUG=0
cargo build --release --offline %_smp_mflags -p rolldown_binding

%install
mkdir -p %buildroot%nodejs_sitelib/%name %buildroot%_bindir
cp -a -- npm/. %buildroot%nodejs_sitelib/%name/
install -Dm644 target/release/librolldown_binding.so \
    %buildroot%_libdir/%name/librolldown_binding.so
ln -rs %buildroot%nodejs_sitelib/%name/bin/cli.mjs %buildroot%_bindir/%name
ln -rs %buildroot%_libdir/%name/librolldown_binding.so \
    %buildroot%nodejs_sitelib/%name/librolldown_binding.so

%files
%_libdir/%name/
%_bindir/%name
%nodejs_sitelib/%name/

%check
export NAPI_RS_NATIVE_LIBRARY_PATH="$(pwd)/target/release/librolldown_binding.so"
test -s "$NAPI_RS_NATIVE_LIBRARY_PATH"

package_dir="$(pwd)/npm"
cli="$package_dir/bin/cli.mjs"
check_dir="$(mktemp -d)"
trap 'rm -rf "$check_dir"' EXIT

mkdir -p "$check_dir/node_modules"
ln -s "$package_dir" "$check_dir/node_modules/rolldown"

(
    cd "$check_dir"

    cat > input.ts <<'EOF_INPUT'
const answer: number = 42;
console.log(`cli-ok ${answer}`);
EOF_INPUT

    "$cli" input.ts -o bundle.js
    node bundle.js > actual.txt
    test "$(cat actual.txt)" = "cli-ok 42"

    cat > rolldown.config.mjs <<'EOF_CONFIG'
import { defineConfig } from "rolldown";

export default defineConfig({
  input: "input.ts",
  output: { file: "configured.js" },
});
EOF_CONFIG

    "$cli" -c rolldown.config.mjs
    node configured.js > actual.txt
    test "$(cat actual.txt)" = "cli-ok 42"

    ROLLDOWN_PACKAGE_DIR="$package_dir" node --input-type=module <<'EOF_API'
const { rolldown } = await import(
  process.env.ROLLDOWN_PACKAGE_DIR + "/dist/index.mjs"
);
const bundle = await rolldown({ input: "input.ts" });
await bundle.write({ file: "api.js" });
await bundle.close();
EOF_API

    node api.js > actual.txt
    test "$(cat actual.txt)" = "cli-ok 42"
)

actual_version="$("$cli" --version)"
if [ "$actual_version" != "rolldown v%version" ]; then
    echo "Expected rolldown v%version, got: $actual_version" >&2
    exit 1
fi

%changelog
* Mon Dec 21 2026 Tatyana Gagina <treza@altlinux.org> 1.5.1-alt1
- Updated from 1.2.13 to 1.5.1 (ALT#61874).

* Wed Oct 14 2026 Tatyana Gagina <treza@altlinux.org> 1.2.13-alt1
- Packaged for Sisyphus.
