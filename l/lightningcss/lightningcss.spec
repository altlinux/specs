Name: lightningcss
Version: 1.33.0
Release: alt1

Summary: Fast CSS parser, transformer, minifier and Node.js native module

License: MPL-2.0
Group: Development/Other
URL: https://github.com/parcel-bundler/lightningcss
# Source-url: https://github.com/parcel-bundler/lightningcss/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml
Patch: lightningcss-native.patch
Patch1: napi-build-no-windows-blobs.patch

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust /proc node

%description
Lightning CSS is a CSS parser, transformer, and minifier written in Rust,
with a native Node.js module.

%prep
%setup -a1
%patch -p1
%patch1 -p1
install -vD %SOURCE2 .cargo/config.toml

%build
%rust_build --manifest-path node/Cargo.toml

%install
install -d %buildroot%_libdir/lightningcss %buildroot/usr/lib/node_modules/lightningcss/node
install -m755 target/release/liblightningcss_node.so %buildroot%_libdir/lightningcss/lightningcss.node
cp -a node/*.js node/*.mjs node/*.d.ts %buildroot/usr/lib/node_modules/lightningcss/node/
install -m644 package.json %buildroot/usr/lib/node_modules/lightningcss/
ln -s %_libdir/lightningcss/lightningcss.node %buildroot/usr/lib/node_modules/lightningcss/lightningcss.node

%files
%doc README.md LICENSE
/usr/lib/node_modules/lightningcss/
%_libdir/lightningcss/

%changelog
* Thu Dec 24 2026 Vitaly Lipatov <lav@altlinux.ru> 1.33.0-alt1
- initial build for Sisyphus.

