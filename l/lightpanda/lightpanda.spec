Name: lightpanda
Version: 1.0.11
Release: alt1

Summary: Lightpanda headless browser
License: AGPL-3.0-only
Group: Networking/WWW
URL: https://lightpanda.io/
VCS: https://github.com/lightpanda-io/browser

ExclusiveArch: aarch64 x86_64

Source0: %name-%version.tar
Source1: crates.tar
Source2: zig-pkg.tar

BuildRequires: /proc
BuildRequires: gcc-c++
BuildRequires: zig rpm-macros-zig
BuildRequires: rust-cargo
BuildRequires: ca-certificates curl
BuildRequires: v8-devel >= 15.5.35.25-alt2
BuildRequires: libicu-devel
BuildRequires: chrpath

%description
The headless browser built from scratch for AI agents and automation

%prep
%setup -a1 -a2
sed -ri '/^\s*\.version\s*=/ s,"[^"]+","%version",' build.zig.zon

%conf
%ifdef bootstrap
cargo vendor --locked --manifest-path src/rust/ffi/Cargo.toml
tar cf %SOURCE1 .cargo vendor
zig build --fetch
tar cf %SOURCE2 --exclude '*/rules' zig-pkg
%endif

%define _zig_system_integration %nil
%define _zig_optimize_mode ReleaseFast

%build
g++ -std=c++20 -fno-rtti -O2 -D'__has_warning(x)=0' \
    -I%_includedir/v8 -I$(echo zig-pkg/v8-*/src) \
    -c v8/bindings.cpp -o v8/bindings.o
printf 'INPUT(%%s %%s %%s %%s %%s)\n' $PWD/v8/bindings.o \
    %_libdir/libv8.so %_libdir/libicuuc.so %_libdir/libicui18n.so \
    $(g++ -print-file-name=libstdc++.so) > libc_v8.so
%zig_build -Dprebuilt_v8_path=$PWD/libc_v8.so

%define _customdocdir %_docdir/%name

%install
install -pm0755 -D zig-out/bin/lightpanda %buildroot%_bindir/lightpanda
install -pm0644 -D SKILL.md %buildroot%_customdocdir/skills/%name/SKILL.md
chrpath -d %buildroot%_bindir/lightpanda

%files
%doc LICENSE README.md
%_bindir/lightpanda

%changelog
* Mon Dec 28 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.0.11-alt1
- 1.0.11

* Thu Dec 24 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.0.10-alt1
- 1.0.10 released
