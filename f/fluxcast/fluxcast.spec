Name: fluxcast
Version: 0.3.0
Release: alt1

Summary: Stream a Linux desktop to a TV

License: GPL-3.0-or-later
Group: Video
URL: https://github.com/IlyaP358/fluxcast
# Source-url: https://github.com/IlyaP358/fluxcast/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Patch0: fluxcast-version.patch
Patch1: fluxcast-runtime-dependencies.patch
Patch2: fluxcast-dlna-portal-imports.patch

BuildArch: noarch
AutoProv: no
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3 python3-module-hatchling
Requires: libayatana-appindicator3-gir

%add_python3_path %_datadir/%name

%description
FluxCast streams a Linux desktop to a TV using Miracast/Wi-Fi Display,
DLNA, or Chromecast. It provides desktop capture, streaming, and a tray UI.

%prep
%setup
%patch0 -p1
%patch1 -p1
%patch2 -p1

%build
%pyproject_build

%install
%pyproject_install
# The upstream wheel contains top-level modules such as main, server and ui.
mkdir -p %buildroot%_datadir
mv %buildroot%python3_sitelibdir %buildroot%_datadir/%name
for launcher in %buildroot%_bindir/fluxcast %buildroot%_bindir/fluxcast-install-system; do
    sed -i "1a import sys; sys.path.insert(0, '%_datadir/%name')" "$launcher"
done
install -Dpm0644 meta/fluxcast.desktop \
    %buildroot%_datadir/applications/fluxcast.desktop
install -Dpm0644 src/assets/flcast_logo_512x512.png \
    %buildroot%_datadir/icons/hicolor/512x512/apps/fluxcast.png
install -Dpm0644 meta/zz-dev.fluxcast.wpa-supplicant.conf \
    %buildroot%_datadir/dbus-1/system.d/zz-dev.fluxcast.wpa-supplicant.conf

%files
%_datadir/%name/
%_bindir/fluxcast
%_bindir/fluxcast-install-system
%_datadir/applications/fluxcast.desktop
%_datadir/icons/hicolor/512x512/apps/fluxcast.png
%_datadir/dbus-1/system.d/zz-dev.fluxcast.wpa-supplicant.conf
%doc README.md LICENSE

%changelog
* Mon Dec 21 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3.0-alt1
- initial build for Sisyphus.

