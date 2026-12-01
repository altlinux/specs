Name: curseradio
Version: 0.2
Release: alt1

Summary: Curses interface for browsing and playing internet radio

License: MIT
Group: Sound
URL: https://github.com/chronitis/curseradio
# No upstream tags or releases; pin the 0.2 source snapshot.
# Source-url: https://github.com/chronitis/curseradio/archive/1bd4bd0faeec675e0647bac9a100b526cba19f8d.tar.gz
Source: %name-%version.tar
Patch: curseradio-http-opml.patch

BuildArch: noarch
AutoProv: nopython3
Requires: /usr/bin/mpv
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-lxml python3-module-requests python3-module-pyxdg

%description
Curseradio is a curses interface for browsing an OPML directory of internet
radio streams and playing them with mpv. It supports keyboard navigation
and a persistent favourites list.

%prep
%setup
%patch -p1

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%_bindir/%name
%python3_sitelibdir/%name/
%python3_sitelibdir/%{pyproject_distinfo %name}/

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2-alt1
- initial build for Sisyphus (closes: #59021)

