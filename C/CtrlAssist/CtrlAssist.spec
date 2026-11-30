Name:    CtrlAssist
Version: 0.5.0
Release: alt1

Summary: Controller Assist for gaming on Linux
License: Apache-2.0
Group:   System/Configuration/Hardware
URL:     https://ctrlassist.readthedocs.io
VCS:     https://github.com/CtrlAssist/CtrlAssist.git

Source: %name-%version.tar
Source1: %name-development-%version.tar

BuildRequires(pre): rpm-macros-rust rpm-macros-systemd
BuildRequires: rpm-build-rust
BuildRequires: gcc-c++
BuildRequires: libudev-devel fontconfig-devel libsystemd-devel
Requires: libGL libEGL libwayland-client libwayland-egl libxkbcommon
%systemd_requires

%description
CtrlAssist brings "controller assist" functionality to Linux gaming by
allowing multiple physical controllers to operate as a single virtual
input device. This enables collaborative play and customizable gamepad
setups, making it easier for players of all ages and abilities to enjoy
games together. While similar features exist on modern game consoles,
CtrlAssist is an open source project that enhances accessibility for PC
gaming, offering additional quality-of-life improvements through virtual
input devices on Linux.

%prep
%setup -a1
%rust_prep
cat >> .cargo/config.toml <<EOF
[source."git+https://github.com/CtrlAssist/evdev?rev=7756d65c810e874d112ce3676ff6f95daba3c67f"]
git = "https://github.com/CtrlAssist/evdev"
rev = "7756d65c810e874d112ce3676ff6f95daba3c67f"
replace-with = "vendored-sources"
EOF

%build
%rust_build

%install
%rust_install ctrlassist ctrlassist-gui ctrlassist-hider

install -Dm644 packaging/freedesktop/io.github.ctrlassist.Gui.desktop \
%buildroot%_desktopdir/io.github.ctrlassist.Gui.desktop

install -Dm644 packaging/systemd/io.github.ctrlassist.Gui.service \
%buildroot%_datadir/dbus-1/services/io.github.ctrlassist.Gui.service

install -Dm644 packaging/systemd/ctrlassist-hider.socket \
%buildroot%_unitdir/ctrlassist-hider.socket
install -Dm644 packaging/systemd/ctrlassist-hider.service \
%buildroot%_unitdir/ctrlassist-hider.service
install -Dm644 packaging/systemd/ctrlassist-daemon.service \
%buildroot%_user_unitdir/ctrlassist-daemon.service
install -Dm644 packaging/systemd/ctrlassist-tray.service \
%buildroot%_user_unitdir/ctrlassist-tray.service
install -Dm644 packaging/systemd/user@.service.d-ctrlassist.conf \
%buildroot%_unitdir/user@.service.d/10-ctrlassist.conf
install -Dm644 packaging/sysusers/ctrlassist.conf \
%buildroot%_sysusersdir/ctrlassist.conf
install -Dm644 packaging/udev/70-ctrlassist.rules \
%buildroot%_udev_rulesdir/70-ctrlassist.rules
install -Dm644 packaging/udev/72-ctrlassist-hide.rules \
%buildroot%_udev_rulesdir/72-ctrlassist-hide.rules
install -Dm644 packaging/modules-load/ctrlassist.conf \
%buildroot%_modules_loaddir/ctrlassist.conf

install -Dd %buildroot%_presetdir
install -Dd %buildroot%_user_presetdir
cat > %buildroot%_presetdir/90-ctrlassist.preset <<'PRESET_EOF'
enable ctrlassist-hider.socket
PRESET_EOF
cat > %buildroot%_user_presetdir/90-ctrlassist.preset <<'PRESET_EOF'
enable ctrlassist-daemon.service
enable ctrlassist-tray.service
PRESET_EOF

install -Dd %buildroot%_datadir/bash-completion/completions
install -Dd %buildroot%_datadir/zsh/site-functions
install -Dd %buildroot%_datadir/fish/vendor_completions.d
COMPLETE=bash target/release/ctrlassist > \
%buildroot%_datadir/bash-completion/completions/ctrlassist
COMPLETE=zsh target/release/ctrlassist > \
%buildroot%_datadir/zsh/site-functions/_ctrlassist
COMPLETE=fish target/release/ctrlassist > \
%buildroot%_datadir/fish/vendor_completions.d/ctrlassist.fish

%pre
%sysusers_create_inline u ctrlassist-hider - "CtrlAssist hiding service" - -

%post
%systemd_post ctrlassist-hider.socket
%systemd_user_post ctrlassist-daemon.service ctrlassist-tray.service
%udev_rules_update

%preun
%systemd_preun ctrlassist-hider.socket
%systemd_user_preun ctrlassist-daemon.service ctrlassist-tray.service

%postun
%systemd_postun ctrlassist-hider.socket
%udev_rules_update

%files
%doc LICENSE README.md packaging/licensing/NOTICE
%_bindir/ctrlassist
%_bindir/ctrlassist-gui
%_bindir/ctrlassist-hider
%_desktopdir/io.github.ctrlassist.Gui.desktop
%_datadir/dbus-1/services/io.github.ctrlassist.Gui.service
%_datadir/bash-completion/completions/ctrlassist
%dir %_datadir/zsh
%dir %_datadir/zsh/site-functions
%_datadir/zsh/site-functions/_ctrlassist
%dir %_datadir/fish
%dir %_datadir/fish/vendor_completions.d
%_datadir/fish/vendor_completions.d/ctrlassist.fish
%_presetdir/90-ctrlassist.preset
%_user_presetdir/90-ctrlassist.preset
%_unitdir/ctrlassist-hider.socket
%_unitdir/ctrlassist-hider.service
%_user_unitdir/ctrlassist-daemon.service
%_user_unitdir/ctrlassist-tray.service
%_unitdir/user@.service.d/10-ctrlassist.conf
%_sysusersdir/ctrlassist.conf
%_udev_rulesdir/70-ctrlassist.rules
%_udev_rulesdir/72-ctrlassist-hide.rules
%_modules_loaddir/ctrlassist.conf

%changelog
* Mon Nov 30 2026 Sergey Palcheh <minergenon@altlinux.org> 0.5.0-alt1
- new version 0.5.0
- package systemd units, sysusers, udev rules and shell completions

* Wed Jun 24 2026 Sergey Palcheh <minergenon@altlinux.org> 0.4.0-alt1
- Initial build for Sisyphus
