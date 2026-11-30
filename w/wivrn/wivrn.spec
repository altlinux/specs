%define _unpackaged_files_terminate_build 1

%global commit1 8b259763fdd23c46592fd4cdd30b4eea997d4b70
%global monado_version 25.1.0

Name:    wivrn
Version: 26.11
Release: alt1

Summary: An OpenXR streaming application to a standalone headset
License: GPL-3.0-or-later
Group:   Games/Other
URL:     https://github.com/WiVRn/WiVRn
VCS:     https://github.com/WiVRn/WiVRn.git

Source:  %name-%version.tar
# Source1-script: .gear/update-monado.sh
Source1: monado-src.tar.bz2

Patch0: 0001-c-multi-early-wake-of-compositor.patch
Patch1: 0002-Use-extern-socket-fd.patch
Patch2: 0003-change-environment-blend-mode-selection-logic.patch
Patch3: 0004-st-oxr-forward-0-refresh-rate.patch
Patch4: 0005-d-steamvr_lh-prevent-crash-on-vive-pro2-WiVRn.patch
Patch5: 0006-st-oxr-push-XrEventDataInteractionProfileChanged-whe.patch
Patch6: 0007-don-t-verify-GL-stuff.patch
Patch7: 0008-configure-u_git_tag-in-WiVRn.patch
Patch8: 0009-a-math-Add-m_relation_history_get_clamped.patch
Patch9: 0010-d-steamvr_lh-Add-LH_MAX_EXTRAPOLATION_MS.patch
Patch10: 0011-st-oxr-add-XR_VALVE_frame_controller_interaction.patch
Patch11: 0012-st-oxr-Add-quirk-to-disable-layerFlags-validation.patch
Patch12: 0013-st-oxr-enable-layer-flags-quirk-for-FS2020.patch
Patch13: 0014-fix-csv_logger-boost-pfr-version.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake gcc-c++ ninja-build extra-cmake-modules git-core
BuildRequires: pkg-config glib2-devel libgio-devel gettext-tools
BuildRequires: libvulkan-devel glslc glslang-devel spirv-tools
BuildRequires: libssl-devel boost-devel boost-locale-devel
BuildRequires: libavcodec-devel libavutil-devel libswresample-devel libdrm-devel
BuildRequires: libx264-devel libsystemd-devel pipewire-libs-devel libavahi-devel
BuildRequires: libnotify-devel nlohmann-json-devel cli11-devel eigen3-devel
BuildRequires: librsvg-devel libarchive-devel libpng-devel
BuildRequires: qt6-base-devel qt6-declarative-devel qcoro6-devel
BuildRequires: kf6-kirigami-devel kf6-ki18n-devel kf6-kcoreaddons-devel
BuildRequires: kf6-qqc2-desktop-style-devel kf6-kiconthemes-devel
BuildRequires: kf6-kirigami kf6-kirigami-addons kf6-kirigami-addons-devel
BuildRequires: libhidapi-devel libusb-devel libuvc-devel librealsense-devel
BuildRequires: libsurvive-devel libopenvr-devel libX11-devel libXext-devel
BuildRequires: libxcb-devel libXrandr-devel libglvnd-devel libudev-devel

Requires: systemd-filesystem

ExclusiveArch: x86_64

%description
WiVRn wirelessly connects a standalone VR headset to a Linux computer.
You can then play PCVR games on the headset while processing is done on
the computer.

Supports a wide range of headsets such as:

Meta Quest 1, 2, 3, 3S, Pro
Pico Neo 3, Pico 4
HTC Vive Focus 3, XR Elite
Samsung Galaxy XR
and most other Android based headsets


%package -n %name-dashboard
Summary: WiVRn dashboard
Group:   Games/Other
Requires: %name = %EVR
Requires: android-tools
Requires: icon-theme-hicolor
Requires: polkit

%description -n %name-dashboard
WiVRn dashboard is a GUI for configuring and controlling WiVRn.

It is used to manage the server configuration, client installation,
and to assist in pairing the headset with the server.

%prep
%setup
%patch13 -p1

mkdir -p _deps/monado-src
tar -xvf %SOURCE1 --strip-components 1 -C _deps/monado-src
pushd _deps/monado-src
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
popd

%build

%cmake \
	-GNinja \
	-DCMAKE_BUILD_TYPE=RelWithDebInfo \
	-DCMAKE_INTERPROCEDURAL_OPTIMIZATION=ON \
	-DCMAKE_PROJECT_VERSION=%monado_version \
	-DENABLE_COLOURED_OUTPUT=OFF \
	-DFETCHCONTENT_BASE_DIR="_deps" \
	-DFETCHCONTENT_FULLY_DISCONNECTED=ON \
	-DGIT_DESC=v%version \
	-DGIT_COMMIT=v%version \
	-DOVR_COMPAT_SEARCH_PATH=%_libdir/OpenComposite:%_libdir/xrizer:/opt/xrizer:/usr/lib/OpenComposite \
	-DWIVRN_BUILD_CLIENT=OFF \
	-DWIVRN_BUILD_DASHBOARD=ON \
	-DWIVRN_BUILD_DISSECTOR=OFF \
	-DWIVRN_BUILD_SERVER=ON \
	-DWIVRN_BUILD_WIVRNCTL=ON \
	-DCMAKE_INSTALL_PREFIX=%prefix \
	-DWIVRN_FEATURE_STEAMVR_LIGHTHOUSE=ON \
	-DWIVRN_USE_NVENC=ON \
	-DWIVRN_USE_PIPEWIRE=ON \
	-DWIVRN_USE_VAAPI=ON \
	-DWIVRN_USE_X264=ON \
	-DWIVRN_USE_VULKAN_ENCODE=ON \
	-Wno-dev

%cmake_build

%install
%cmake_install

%find_lang %name-dashboard

%files
%doc COPYING LICENSE* README*
%_bindir/wivrnctl
%_bindir/wivrn-server
%_datadir/bash-completion/completions/wivrnctl
%_datadir/zsh/site-functions/_wivrnctl
%dir %_libdir/%name
%_libdir/%name/libopenxr_wivrn.so
%_libdir/%name/libmonado_wivrn.so
%_libdir/%name/libmonado_wivrn.so.25
%_libdir/%name/libmonado_wivrn.so.25.1.0
%dir %_datadir/openxr
%dir %_datadir/openxr/1
%_datadir/openxr/1/openxr_wivrn.json
%_userunitdir/wivrn.service
%dir %_libexecdir/firewalld
%dir %_libexecdir/firewalld/services
%_libexecdir/firewalld/services/wivrn.xml

%files -n %name-dashboard -f %name-dashboard.lang
%_bindir/wivrn-dashboard
%_desktopdir/io.github.wivrn.wivrn.desktop
%_iconsdir/hicolor/scalable/apps/io.github.wivrn.wivrn.svg
%dir %_datadir/metainfo
%_datadir/metainfo/io.github.wivrn.wivrn.metainfo.xml

%changelog
* Mon Nov 30 2026 Sergey Palcheh <minergenon@altlinux.org> 26.11-alt1
- new version 26.11
- update bundled Monado to 8b259763

* Mon Sep 14 2026 Sergey Palcheh <minergenon@altlinux.org> 26.9-alt1
- new version 26.9

* Wed Jul 15 2026 Sergey Palcheh <minergenon@altlinux.org> 26.6.2-alt1
- new version 26.6.2

* Sat Jun 20 2026 Sergey Palcheh <minergenon@altlinux.org> 26.6.1-alt1
- new version 26.6.1

* Sat Jun 13 2026 Sergey Palcheh <minergenon@altlinux.org> 26.6-alt1
- initial build for ALT Sisyphus

