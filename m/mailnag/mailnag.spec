Name: mailnag
Version: 2.2.0
Release: alt1

Summary: Extensible mail notification daemon

License: GPL-2.0-or-later
Group: Networking/Mail
URL: https://github.com/pulb/mailnag
# Source-url: https://github.com/pulb/mailnag/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
# Arch Linux: upstream PRs #232 and #249
Patch0: mailnag-python312-1.patch
Patch1: mailnag-python312-2.patch
Patch2: mailnag-python312-3.patch
Patch3: mailnag-python312-4.patch
Patch4: mailnag-python312-5.patch
Patch5: mailnag-maildir-1.patch
Patch6: mailnag-maildir-2.patch

BuildArch: noarch
AutoProv: no
# Loaded by Gst.ElementFactory at runtime; Python/typelib autorequires cannot see it.
Requires: gst-plugins-base1.0
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3 rpm-build-gir
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: gettext-tools desktop-file-utils python3-module-pytest

%description
Mailnag checks POP3 and IMAP servers and local Maildir folders for new mail.
It provides desktop-independent plugins for visual and sound notifications,
script execution and other actions, and can be extended with more plugins.
The GTK configuration tool manages mail accounts and plugins.

%prep
%setup
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1

%build
%pyproject_build

%install
%pyproject_install
%find_lang %name

%check
PYTHONPATH=. python3 -m pytest -q tests/test_common_mutf7.py
desktop-file-validate %buildroot%_desktopdir/%name.desktop
desktop-file-validate %buildroot%_desktopdir/%name-config.desktop

%files -f %name.lang
%doc AUTHORS LICENSE NEWS README.md
%_bindir/%name
%_bindir/%name-config
%python3_sitelibdir/Mailnag/
%python3_sitelibdir/%{pyproject_distinfo %name}/
%_datadir/%name/
%_datadir/metainfo/%name.appdata.xml
%_desktopdir/%{name}*.desktop
%_iconsdir/hicolor/*/apps/%{name}*.png

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 2.2.0-alt1
- initial build for Sisyphus (closes: #41601)

