Name: cutecosmic
Version: 0.2.0
Release: alt1

Summary: Qt platform theme for the COSMIC desktop environment

License: GPL-3.0-or-later
Group: Graphical desktop/Other
URL: https://github.com/IgKh/cutecosmic
# Source-url: https://github.com/IgKh/cutecosmic/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml

Patch0: 0001-apply-explicit-color-scheme-before-watcher.patch

BuildRequires(pre): rpm-macros-cmake rpm-macros-qt6 rpm-macros-rust
BuildRequires: rpm-build-cmake rpm-build-rust gcc-c++
BuildRequires: qt6-base-devel qt6-declarative-devel corrosion /proc

%description
CuteCosmic integrates Qt applications with the COSMIC desktop environment.
Its platform theme follows COSMIC color palettes, fonts, icon themes and
file dialog settings.

%prep
%setup -a1
%patch0 -p1
install -Dpm644 %SOURCE2 bindings/.cargo/config.toml

%build
export CARGO_NET_OFFLINE=true
%cmake -DCMAKE_BUILD_TYPE=Release -DFETCHCONTENT_FULLY_DISCONNECTED=ON
%cmake_build

%install
%cmake_install

%files
%_qt6_plugindir/platformthemes/libcutecosmictheme.so
%doc README.md COPYING

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.0-alt1
- initial build for Sisyphus (closes: #59233)

