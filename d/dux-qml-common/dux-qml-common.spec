%define _unpackaged_files_terminate_build 1

%def_with check

Name: dux-qml-common
Version: 2.1.0.17
Release: alt1

Summary: Shared QML widgets for Dux applications
License: MIT
Group: Graphical desktop/Other
Url: https://duxlabs.dev/
Vcs: https://github.com/duxlabs-dev/dux-qml-common.git
BuildArch: noarch

Source0: %name-%version.tar

BuildRequires: node

%description
Dux QML Common provides shared widgets, theming helpers, a file
browser, and lock screen components for Dux Labs applications.

%prep
%setup -q

%install
install -d -m 0755 %buildroot%_datadir/dux-qml-common
cp -a DCommon %buildroot%_datadir/dux-qml-common/

%check
node tests/run.mjs

%files
%doc README.md LICENSE SHAPES.md VERSION
%_datadir/dux-qml-common

%changelog
* Tue Dec 01 2026 Timofei Fedotov <sovtouch@altlinux.org> 2.1.0.17-alt1
- Initial build for ALT Sisyphus.
