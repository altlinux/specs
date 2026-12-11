%set_python3_req_method strict
# scandir and typing_extensions are fallbacks for older Python versions.
# shtab provides optional shell completion.
%add_python3_req_skip scandir shtab typing_extensions

Name: trash-cli
Version: 0.26.9.29
Release: alt1

Summary: Command line interface to the freedesktop.org trashcan

License: GPL-2.0-or-later
Group: File tools
URL: https://github.com/andreafrancia/trash-cli
# Source-url: https://github.com/andreafrancia/trash-cli/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch
AutoProv: no
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-pytest python3-module-flexmock
BuildRequires: python3-module-psutil python3-module-six python3-module-yaml

%description
trash-cli moves files and directories to the freedesktop.org trashcan,
recording their original paths, deletion dates and permissions. It can
list, restore and remove trashed files and shares the trashcan with
GNOME, KDE and Xfce.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
python3 -m pytest -m 'not slow'

%files
%doc README.rst HISTORY.txt COPYING
%_bindir/trash*
%_man1dir/trash*.1*
%python3_sitelibdir/trashcli/
%python3_sitelibdir/%{pyproject_distinfo trash-cli}/

%changelog
* Thu Dec 10 2026 Vitaly Lipatov <lav@altlinux.ru> 0.26.9.29-alt1
- initial build for ALT Linux.

