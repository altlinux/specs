%define _unpackaged_files_terminate_build 1

Name:      flatpak-fonts-config
Version:   0.1
Release:   alt1

Summary:   Fontconfig configuration for Flatpak runtimes
License:   MIT
Group:     System/Configuration/Other

URL:       https://altlinux.space/alt-hub/flatpak-fonts-config
VCS:       https://altlinux.space/alt-hub/flatpak-fonts-config
Source:    05-flatpak-fontpath.conf
Source1:   50-flatpak.conf

Requires:  fontconfig
BuildArch: noarch

%description
Fontconfig rules for Flatpak runtimes. They make fonts mounted by Flatpak
from the host (/run/host/fonts, /run/host/local-fonts and
/run/host/user-fonts) visible to applications inside the sandbox, generate
separate font caches for the runtime and remap host font directories via
/run/host/font-dirs.xml.

%install
install -d %buildroot%_sysconfdir/fonts/conf.d
install -m0644 %SOURCE0 %buildroot%_sysconfdir/fonts/conf.d/
install -m0644 %SOURCE1 %buildroot%_sysconfdir/fonts/conf.d/
install -d %buildroot%_prefix/lib/fontconfig/cache

%files
%_sysconfdir/fonts/conf.d/05-flatpak-fontpath.conf
%_sysconfdir/fonts/conf.d/50-flatpak.conf
%dir %_prefix/lib/fontconfig/cache

%changelog
* Fri Dec 25 2026 Anton Osipov <radiolamp@altlinux.org> 0.1-alt1
- Initial build.
