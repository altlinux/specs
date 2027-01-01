%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}
%define	oname emulationstation

Summary: A cross-platform graphical front-end for emulators
Name: emulationstation-batocera
Epoch: 1
Version: 39
Release: alt18.git5729b93
License: MIT
Group: Emulators
Url: https://github.com/Maks1mS/batocera-emulationstation

Source0: %{name}-%{version}.tar.gz
Source1: es_icon.png
# Sample config file
Source2: es_systems.cfg
Source3: themes.tar.gz
Source4: run_emulationstation.sh
Source5: quirks.tar.gz
Source6: get_setting.sh
Source7: set_setting.sh
Source8: runemu.sh
Source9: setsettings.sh
Source10: start_dolphin_gc.sh
Source11: start_dolphin_wii.sh
Source12: start_scummvm.sh
Source13: start_mame.sh
Source14: freej2me.sh
Source15: easyrpg.sh
Source16: amionline

Patch0: 0001-Switch-to-system-version-of-Pugixml.patch

BuildRequires(Pre):  rpm-macros-cmake rpm-build-python3
BuildRequires:  libalsa-devel
BuildRequires:  boost-devel
BuildRequires:  cmake gcc-c++
BuildRequires:  eigen3-devel rapidjson-devel
BuildRequires:  libfreeimageplus-devel libfreeimage-devel
BuildRequires:  libfreetype-devel
BuildRequires:  gcc-c++ cmake
BuildRequires:  libSDL2-devel
BuildRequires:  boost-devel
BuildRequires:  libcurl-devel libvlc-devel
BuildRequires:  libpugixml-devel
BuildRequires:  libcec-devel libudev-devel
BuildRequires:  libSDL2-devel libSDL2_mixer-devel
BuildRequires:  libglvnd-devel
BuildRequires:  pkgconfig(sdbus-c++)

Requires:       poppler-utils
Requires:       p7zip
# game-guides-tool + the sdl2text guide viewer (the runemu.sh guide
# integration), packaged separately from the ROCKNIX sdl2text app
Requires:       sdl2text

Conflicts: emulationstation
Obsoletes: emulationstation

%description
A graphical and themeable front-end for emulators with controller navigation:
it allows you to access all your favorite games in one place, even without a
keyboard!
WARNING: Before running this program you will have customize the provided
sample system config file, according to the SYSTEMS.md instructions. If you
forget to do this, the program will not run at all or will crash.

This is version of original ES from Batocera project.

%prep
%setup -qn %{name}-%{version} -a 3 -a 5

%patch0 -p1

# Fix perms
chmod 0755 resources/help

%build

cmake . \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DDISABLE_KODI=1 \
    -DENABLE_FILEMANAGER=0 \
    -DEXPERIMENTAL_COMMON_LINUX=1 \
    -DUSE_SYSTEM_PUGIXML=1 -DCEC=0 \
    -DCMAKE_CXX_STANDARD=20 \
    -DCMAKE_CXX_STANDARD_REQUIRED=ON \
%ifarch aarch64
    -DUSE_GLES2=1
%else
    -DUSE_GL=1
%endif

%make_build

%install
%makeinstall_std PREFIX=%_prefix

mkdir -p %{buildroot}%{_datadir}/%{name}/resources
cp -r resources/* %{buildroot}%{_datadir}/%{name}/resources/

# Install our stuff: icon and sample config file
mkdir -p %{buildroot}%{_sysconfdir}/%{name}/gamelists
install -D -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/pixmaps/es_icon.png
install -m 0644 %{SOURCE2} %{buildroot}%{_sysconfdir}/%{name}/es_systems.cfg
install -m 0775 %{SOURCE4} %{buildroot}%{_bindir}/run_emulationstation

# Install themes
cp -R ./themes %{buildroot}%{_datadir}/%{name}/

# Install device quirks
cp -R ./quirks %{buildroot}%{_datadir}/%{name}/

# Install the get_setting stand-in for ROCKNIX tools (wifictl)
install -D -m 0755 %{SOURCE6} %{buildroot}%{_bindir}/get_setting

# Install the set_setting counterpart and the adapted game launcher
install -D -m 0755 %{SOURCE7} %{buildroot}%{_bindir}/set_setting
install -D -m 0755 %{SOURCE8} %{buildroot}%{_bindir}/runemu.sh
install -D -m 0755 %{SOURCE9} %{buildroot}%{_bindir}/setsettings.sh

# Install the standalone emulator launchers (dolphin/scummvm/mame) and the
# libretro core setup helpers (freej2me/easyrpg) runemu.sh dispatches to
install -D -m 0755 %{SOURCE10} %{buildroot}%{_bindir}/start_dolphin_gc.sh
install -D -m 0755 %{SOURCE11} %{buildroot}%{_bindir}/start_dolphin_wii.sh
install -D -m 0755 %{SOURCE12} %{buildroot}%{_bindir}/start_scummvm.sh
install -D -m 0755 %{SOURCE13} %{buildroot}%{_bindir}/start_mame.sh
install -D -m 0755 %{SOURCE14} %{buildroot}%{_bindir}/freej2me.sh
install -D -m 0755 %{SOURCE15} %{buildroot}%{_bindir}/easyrpg.sh
install -D -m 0755 %{SOURCE16} %{buildroot}%{_bindir}/amionline

# Let the active local session manage rfkill without root, as
# EmulationStation (through wifictl) expects; brightness goes through
# logind SetBrightness + polkit instead (see below).
mkdir -p %buildroot%_udevrulesdir
cat >%buildroot%_udevrulesdir/90-emulationstation-common-linux.rules <<'EOF'
# rfkill: grant the active session an ACL so wifictl enable/disable
# (rfkill block/unblock) works for a regular user
ACTION=="add", SUBSYSTEM=="misc", KERNEL=="rfkill", TAG+="uaccess"
EOF

# Brightness: the ALT logind policy does not declare the SetBrightness
# action, so declare it here and authorize the active video-group
# session - EmulationStation calls SetBrightness over D-Bus instead of
# writing /sys/class/backlight directly (which requires root).
mkdir -p %buildroot%_datadir/polkit-1/actions %buildroot%_datadir/polkit-1/rules.d

cat >%buildroot%_datadir/polkit-1/actions/org.freedesktop.login1.session.set-brightness.action <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE policyconfig PUBLIC "-//freedesktop//DTD polkit Policy Configuration 1.0//EN" "http://www.freedesktop.org/software/polkit/policyconfig-1.dtd">
<policyconfig>
  <vendor>ALT Linux</vendor>
  <vendor_url>https://www.altlinux.org/</vendor_url>

  <action id="org.freedesktop.login1.session.set-brightness">
    <description>Set the backlight brightness of the active session</description>
    <message>Authentication is required to set the backlight brightness.</message>
    <defaults>
      <allow_any>no</allow_any>
      <allow_inactive>no</allow_inactive>
      <allow_active>no</allow_active>
    </defaults>
  </action>
</policyconfig>
EOF

cat >%buildroot%_datadir/polkit-1/rules.d/50-emulationstation-brightness.rules <<'EOF'
// Allow members of the video group in the active local session to set
// the backlight brightness through logind (EmulationStation).
polkit.addRule(function(action, subject) {
    if (action.id == "org.freedesktop.login1.session.set-brightness" &&
        subject.isInGroup("video") && subject.active) {
        return polkit.Result.YES;
    }
});
EOF

# Provide a .desktop file
mkdir -p %{buildroot}%{_datadir}/applications/
cat > %{buildroot}%{_datadir}/applications/%{name}.desktop <<EOF
[Desktop Entry]
Name=%{oname}
GenericName=%{oname}
Comment= A cross-platform graphical front-end for emulators
Comment[it]= Un front-end grafico per emulatori multi-piattaforma
Comment[ru]= Кросс-плаформенная графическая оболочка для эмуляторов
Exec=run_emulationstation
Icon=es_icon
StartupNotify=true
Terminal=false
Type=Application
Categories=Game;Simulation;
EOF

rm -rf %{buildroot}%{_includedir}

%find_lang emulationstation2

%files -f emulationstation2.lang
%doc GAMELISTS.md LICENSE.md README.md SYSTEMS.md THEMES.md
%dir %{_datadir}/%{name}
%dir %{_sysconfdir}/%{name}/gamelists/
%dir %{_datadir}/%{name}/themes/
%dir %{_datadir}/%{name}/themes/simple/
%config(noreplace) %{_datadir}/%{name}/themes/simple/*
%config(noreplace) %{_sysconfdir}/%{name}/es_systems.cfg
%{_bindir}/%oname
%{_bindir}/run_emulationstation
%{_bindir}/get_setting
%{_bindir}/set_setting
%{_bindir}/runemu.sh
%{_bindir}/setsettings.sh
%{_bindir}/start_dolphin_gc.sh
%{_bindir}/start_dolphin_wii.sh
%{_bindir}/start_scummvm.sh
%{_bindir}/start_mame.sh
%{_bindir}/freej2me.sh
%{_bindir}/easyrpg.sh
%{_bindir}/amionline
%_udevrulesdir/90-emulationstation-common-linux.rules
%_datadir/polkit-1/actions/org.freedesktop.login1.session.set-brightness.action
%_datadir/polkit-1/rules.d/50-emulationstation-brightness.rules
%{_datadir}/%{name}/
%{_datadir}/pixmaps/es_icon.png
%{_datadir}/applications/%{name}.desktop
%_libexecdir/libid3v2lib.a

%changelog
* Wed May 27 2026 Artyom Bystrov <arbars@altlinux.org> 1:39-alt18.git5729b93
- Dual-screen systems adaptation (RG DS, Retroid 5 with screen addon)
- Total rework of emulationstation-common

* Wed May 27 2026 Artyom Bystrov <arbars@altlinux.org> 1:39-alt17.gitc3d5c67
- Fixed build with GCC15
- Set bluetooth behavior (at last time, i hope).

* Fri Apr 17 2026 Artyom Bystrov <arbars@altlinux.org> 1:39-alt16.gitc3d5c67
- Fixed bluetooth behavior

* Tue Oct 28 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt15.gitc3d5c67
- Update run script

* Mon Oct 27 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt14.gitc3d5c67
- Update run script

* Sun Oct 26 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt13.gitc3d5c67
- Add quotes for every variabels
- Change wrong variable for themes path

* Fri Oct 24 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt12.gitc3d5c67
- Fix definitions of variable in run script

* Thu Oct 23 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt11.gitc3d5c67
- Fix mistype in run script

* Tue Oct 21 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt10.gitc3d5c67
- Add path for log directory
- Update theme adding scheme

* Mon Oct  6 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt9.gitc3d5c67
- Fix path for copying themes in run_emulationstation

* Thu Oct  2 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt8.gitc3d5c67
- Fix path for copying themes

* Thu Oct  2 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt7.gitc3d5c67
- Add check of es_systems.cfg
- Update es_systems.cfg

* Wed Oct  1 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt6.gitc3d5c67
- WiFi settings is working now

* Tue Sep 30 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt5.gitc3d5c67
- Fix name of API

* Mon Sep 29 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt4.gitc3d5c67
- Fix defining custom paths

* Tue Sep 23 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt3.gitc3d5c67
- Minor cleanup
- Fix path to resource dir in run_emulationstation script

* Tue Sep 23 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt2.gitc3d5c67
- Update sources

* Tue Aug 26 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt1.gitc3d5c67
- Update sources
- Fix bluetooth control

* Fri Mar 21 2025 Artyom Bystrov <arbars@altlinux.org> 1:39-alt1.git07e87f4
- Switch to fork of Maks1mS@ with next improvements:
- Add basic common linux API system
- Fixed query battery information for gaming handhelds
- Switch power options on systemctl base
- Basic bluetooth control support
- Add TIMEZONES support
- Update pugixml patch

* Mon Sep 2 2024 Artyom Bystrov <arbars@altlinux.org> 39-alt1.gitde2cc99
- Initial release