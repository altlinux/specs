%define _unpackaged_files_terminate_build 1

%def_with check

Name: dux-greeter
Version: 2.1.2
Release: alt1

Summary: Dux Shell greetd login screen
License: MIT
Group: Graphical desktop/Other
Url: https://duxlabs.dev/
Vcs: https://github.com/duxlabs-dev/dux-greeter.git

ExclusiveArch: %go_arches

Source0: %name-%version.tar
Source1: vendor.tar
Patch0: dux-greeter-system-dcommon.patch

Requires: quickshell
Requires: greetd
Provides: greetd-greeter

BuildRequires(pre): rpm-build-golang
BuildRequires: golang >= 1.27
BuildRequires: dux-qml-common

%description
DMS Greeter is a greetd login screen with the Dux Shell appearance.
It embeds the Quickshell UI in a single pure-Go dms-greeter binary
and supports several Wayland compositors.

%prep
%setup -a1
%autopatch -p1

%build
export GOFLAGS=-mod=vendor

%make_build -C core all \
    VERSION=%version \
    COMMIT=c1e6a035 \
    DCOMMON_DIR=%_datadir/dux-qml-common/DCommon

%install
%make -C core install DESTDIR=%buildroot PREFIX=%_prefix

install -Dm644 assets/systemd/sysusers-dms-greeter.conf \
    %buildroot%_sysusersdir/dms-greeter.conf

install -Dm644 assets/systemd/tmpfiles-dms-greeter.conf \
    %buildroot%_tmpfilesdir/dms-greeter.conf

%check
export GOFLAGS=-mod=vendor
make -C core test

%files
%doc README.md LICENSE
%_bindir/dms-greeter
%_datadir/bash-completion/completions/dms-greeter
%_datadir/zsh/site-functions/_dms-greeter
%_datadir/fish/vendor_completions.d/dms-greeter.fish
%_sysusersdir/dms-greeter.conf
%_tmpfilesdir/dms-greeter.conf

%changelog
* Tue Dec 01 2026 Timofei Fedotov <sovtouch@altlinux.org> 2.1.2-alt1
- Initial build for ALT Sisyphus.
