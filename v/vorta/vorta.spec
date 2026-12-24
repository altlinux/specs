%define _unpackaged_files_terminate_build 1
%def_with check

Name: vorta
Version: 0.12.2
Release: alt2
Summary: Desktop Backup Client for Borg Backup

License: GPL-3.0-only
Group: Archiving/Backup
URL: https://vorta.borgbase.com
VCS: https://github.com/borgbase/vorta

BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3(setuptools)

%if_with check
BuildRequires: python3(pytest)
BuildRequires: python3(peewee)
BuildRequires: python3(PyQt6)
BuildRequires: python3(psutil)
BuildRequires: python3-module-pytest-qt
BuildRequires: python3(kaleido)
BuildRequires: python3-module-pytest-mock
BuildRequires: borg
BuildRequires: openssh-common
BuildRequires: xvfb-run
BuildRequires: xorg-xvfb
BuildRequires: /proc
%endif

Requires: borg

# These modules belong to macOS-only code paths. The automatic Python
# dependency generator cannot account for the platform checks.
%filter_from_requires /^python3(CoreWLAN) /d
%filter_from_requires /^python3(Foundation) /d
%filter_from_requires /^python3(objc) /d

%description
Vorta is a backup client for Linux desktops. It integrates the
mighty BorgBackup with your desktop environment to protect your
data from disk failure, ransomware and theft.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install
install -Dm0644 src/vorta/assets/metadata/com.borgbase.Vorta.desktop \
    %buildroot%_desktopdir/com.borgbase.Vorta.desktop

install -Dm0644 src/vorta/assets/icons/icon.svg \
    %buildroot%_datadir/icons/hicolor/scalable/apps/com.borgbase.Vorta.svg

%check
export QT_QPA_PLATFORM=offscreen
export TMPDIR=/tmp
export PYTEST_ADDOPTS='--deselect=tests/integration/test_archives.py::test_mount'
xvfb-run -a /bin/sh -e <<'EOF'
%pyproject_run_pytest
EOF
desktop-file-validate %buildroot%_desktopdir/com.borgbase.Vorta.desktop

%files
%doc README.md LICENSE.txt
%_bindir/%name
%python3_sitelibdir_noarch/%name
%python3_sitelibdir_noarch/%name-%version.dist-info
%_desktopdir/com.borgbase.Vorta.desktop
%_datadir/icons/hicolor/scalable/apps/com.borgbase.Vorta.svg

%changelog
* Wed Dec 23 2026 Vladislav Eliseev <general@altlinux.org> 0.12.2-alt2
- Added in build requires /proc for tests.

* Thu Dec 10 2026 Vladislav Eliseev <general@altlinux.org> 0.12.2-alt1
- Initial build for ALT.
