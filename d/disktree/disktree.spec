%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

Name: disktree
Version: 1.6.0
Release: alt1

Summary: GPUI treemap explorer for disk usage, in Omarchy's visual language
License: MIT
Group: Development/Tools
Url: https://github.com/tobi/disktree
Vcs: https://github.com/tobi/disktree

ExcludeArch: %ix86

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: cargo-config.toml
Patch0: %name-%version-alt.patch

BuildRequires: rust-cargo
BuildRequires: gcc-c++
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(xkbcommon-x11)

%description
Find what is filling a disk, mark what should go, and remove it - with the
volume's free space in view the whole time.

%prep
%setup -a1
%autopatch -p1
[ -d .cargo ] || mkdir .cargo
cat %_sourcedir/cargo-config.toml >> .cargo/config.toml

%build
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
export CARGO_PROFILE_RELEASE_OPT_LEVEL=3
export CARGO_PROFILE_RELEASE_DEBUG=true
export CARGO_PROFILE_RELEASE_STRIP=none
export CARGO_PROFILE_RELEASE_LTO=thin
cargo build %_smp_mflags --release --offline

%install
install -vpD -m0755 target/release/disktree -t %buildroot%_bindir
install -vpD -m0644 assets/disktree.svg -t %buildroot%_iconsdir/hicolor/scalable/apps

mkdir -p %buildroot%_desktopdir
sed -e "s|@BINDIR@|%_bindir|" -e "s|@VERSION@|%version|" \
    packaging/disktree.desktop.in > %buildroot%_desktopdir/disktree.desktop

%files
%_bindir/disktree
%_iconsdir/hicolor/scalable/apps/disktree.svg
%_desktopdir/disktree.desktop

%changelog
* Tue Dec 29 2026 Anton Zhukharev <ancieg@altlinux.org> 1.6.0-alt1
- Updated to 1.6.0.

* Fri Dec 11 2026 Anton Zhukharev <ancieg@altlinux.org> 1.5.0-alt1
- Updated to 1.5.0.

* Thu Nov 05 2026 Anton Zhukharev <ancieg@altlinux.org> 0.11.0-alt1
- Updated to 0.11.0.

* Sun Sep 27 2026 Anton Zhukharev <ancieg@altlinux.org> 0.10.1-alt1
- Updated to 0.10.1.

* Fri Sep 25 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.1-alt1
- Packaged for ALT Sisyphus.
