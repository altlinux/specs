%define _unpackaged_files_terminate_build 1

%def_with check

Name: dux-greeter
Version: 2.1.2
Release: alt2

Summary: Dux Shell greetd login screen
License: MIT
Group: Graphical desktop/Other
Url: https://duxlabs.dev/
Vcs: https://github.com/duxlabs-dev/dux-greeter.git

ExclusiveArch: %go_arches

Source0: %name-%version.tar
Source1: vendor.tar
Source2: dux-greeter-niri.toml
Source3: dux-greeter-hyprland.toml
Source4: dux-greeter-sway.toml
Source5: dux-greeter-scroll.toml
Source6: dux-greeter-miracle.toml
Source7: dux-greeter-mango.toml
Source8: dux-greeter-labwc.toml
Patch0: dux-greeter-system-dcommon.patch
Patch1: dux-greeter-use-alt-greeter-user.patch

BuildRequires(pre): rpm-build-golang
BuildRequires(pre): rpm-macros-alternatives
BuildRequires: golang >= 1.27
BuildRequires: dux-qml-common

Requires: quickshell
Requires: greetd
Requires: %name-config
Provides: greetd-greeter

%description
DMS Greeter is a greetd login screen with the Dux Shell appearance.
It embeds the Quickshell UI in a single pure-Go dms-greeter binary
and supports several Wayland compositors.

%ifnarch %ix86
%package config-niri
Summary: Configuration for launching Dux Greeter with niri
Group: Graphical desktop/Other
ExcludeArch: %ix86
Requires: %name = %EVR
Requires: niri
Provides: %name-config

%description config-niri
Configuration for running Dux Greeter under niri via greetd.

%package config-hyprland
Summary: Configuration for launching Dux Greeter with Hyprland
Group: Graphical desktop/Other
ExcludeArch: %ix86
Requires: %name = %EVR
Requires: hyprland
Provides: %name-config

%description config-hyprland
Configuration for running Dux Greeter under Hyprland via greetd.
%endif

%package config-sway
Summary: Configuration for launching Dux Greeter with Sway
Group: Graphical desktop/Other
Requires: %name = %EVR
Requires: sway
Provides: %name-config

%description config-sway
Configuration for running Dux Greeter under Sway via greetd.

%package config-scroll
Summary: Configuration for launching Dux Greeter with Scroll
Group: Graphical desktop/Other
Requires: %name = %EVR
# Require the executable rather than guessing the ALT RPM package name.
Requires: xforms
Provides: %name-config

%description config-scroll
Configuration for running Dux Greeter under Scroll via greetd.

%package config-miracle
Summary: Configuration for launching Dux Greeter with Miracle WM
Group: Graphical desktop/Other
Requires: %name = %EVR
Requires: miracle-wm
Provides: %name-config

%description config-miracle
Configuration for running Dux Greeter under Miracle WM via greetd.

%package config-mango
Summary: Configuration for launching Dux Greeter with MangoWC
Group: Graphical desktop/Other
Requires: %name = %EVR
Requires: mangowc
Provides: %name-config

%description config-mango
Configuration for running Dux Greeter under MangoWC via greetd.

%package config-labwc
Summary: Configuration for launching Dux Greeter with labwc
Group: Graphical desktop/Other
Requires: %name = %EVR
Requires: labwc
Provides: %name-config

%description config-labwc
Configuration for running Dux Greeter under labwc via greetd.

%prep
%setup -a1
%autopatch -p1

%build
export GOFLAGS=-mod=vendor

test -f %_datadir/dux-qml-common/DCommon/Widgets/DIcon.qml

%make_build -C core all \
    VERSION=%version \
    COMMIT=c1e6a035 \
    DCOMMON_DIR=%_datadir/dux-qml-common/DCommon

%install
%make -C core install DESTDIR=%buildroot PREFIX=%_prefix

install -Dm644 assets/systemd/tmpfiles-dms-greeter.conf \
    %buildroot%_tmpfilesdir/dms-greeter.conf

# Per-compositor greetd configs. dms-greeter creates its compositor config.
%ifnarch %ix86
install -Dm644 %SOURCE2 %buildroot%_sysconfdir/greetd/greeters/dux-greeter-niri.toml
install -Dm644 %SOURCE3 %buildroot%_sysconfdir/greetd/greeters/dux-greeter-hyprland.toml
%endif
install -Dm644 %SOURCE4 %buildroot%_sysconfdir/greetd/greeters/dux-greeter-sway.toml
install -Dm644 %SOURCE5 %buildroot%_sysconfdir/greetd/greeters/dux-greeter-scroll.toml
install -Dm644 %SOURCE6 %buildroot%_sysconfdir/greetd/greeters/dux-greeter-miracle.toml
install -Dm644 %SOURCE7 %buildroot%_sysconfdir/greetd/greeters/dux-greeter-mango.toml
install -Dm644 %SOURCE8 %buildroot%_sysconfdir/greetd/greeters/dux-greeter-labwc.toml

# ALT alternatives descriptors, same master as greetd-regreet.
mkdir -p %buildroot%_altdir
register_greeter_config() {
    compositor="$1"
    priority="$2"
    echo "%_sysconfdir/greetd/config.toml %_sysconfdir/greetd/greeters/dux-greeter-${compositor}.toml ${priority}" \
        > "%buildroot%_altdir/greetd-dux-greeter-${compositor}"
}
%ifnarch %ix86
register_greeter_config niri 20
register_greeter_config hyprland 21
%endif
register_greeter_config sway 22
register_greeter_config scroll 23
register_greeter_config miracle 24
register_greeter_config mango 25
register_greeter_config labwc 26

%check
%if_with check
export GOFLAGS=-mod=vendor
make -C core test
%endif

%files
%doc README.md LICENSE
%_bindir/dms-greeter
%_datadir/bash-completion/completions/dms-greeter
%_datadir/zsh/site-functions/_dms-greeter
%_datadir/fish/vendor_completions.d/dms-greeter.fish
%_tmpfilesdir/dms-greeter.conf

%ifnarch %ix86
%files config-niri
%_altdir/greetd-dux-greeter-niri
%config(noreplace) %_sysconfdir/greetd/greeters/dux-greeter-niri.toml

%files config-hyprland
%_altdir/greetd-dux-greeter-hyprland
%config(noreplace) %_sysconfdir/greetd/greeters/dux-greeter-hyprland.toml
%endif

%files config-sway
%_altdir/greetd-dux-greeter-sway
%config(noreplace) %_sysconfdir/greetd/greeters/dux-greeter-sway.toml

%files config-scroll
%_altdir/greetd-dux-greeter-scroll
%config(noreplace) %_sysconfdir/greetd/greeters/dux-greeter-scroll.toml

%files config-miracle
%_altdir/greetd-dux-greeter-miracle
%config(noreplace) %_sysconfdir/greetd/greeters/dux-greeter-miracle.toml

%files config-mango
%_altdir/greetd-dux-greeter-mango
%config(noreplace) %_sysconfdir/greetd/greeters/dux-greeter-mango.toml

%files config-labwc
%_altdir/greetd-dux-greeter-labwc
%config(noreplace) %_sysconfdir/greetd/greeters/dux-greeter-labwc.toml

%changelog
* Wed Dec 02 2026 Timofei Fedotov <sovtouch@altlinux.org> 2.1.2-alt2
- Add and delete unuseful configs.

* Tue Dec 01 2026 Timofei Fedotov <sovtouch@altlinux.org> 2.1.2-alt1
- Initial build for ALT Sisyphus.
