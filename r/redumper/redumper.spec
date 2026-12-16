%define _unpackaged_files_terminate_build 1

Name: redumper
Version: 776
Release: alt1

Summary: Low level CD dumper utility
License: GPL-3.0
Group: Archiving/Cd burning
Url: https://github.com/superg/redumper
Vcs: https://github.com/superg/redumper

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: ctest
BuildRequires: clang clang-tools
BuildRequires: libstdc++-devel-static
BuildRequires: libgtest-devel

%description
redumper is a cross-platform command-line tool for creating accurate optical
disc dumps. It provides a low-level, byte-perfect workflow for CDs, including
incremental refinement, SCSI/C2 error recovery, raw subchannel preservation,
and automatic audio-offset detection. It also supports dumping of DVD, HD DVD,
and Blu-ray media.
redumper was originally created for the Redump disc-preservation initiative and
is now the default dumping software used for Redump optical-disc submissions.

%prep
%setup

%build
%cmake -G Ninja -DCMAKE_BUILD_TYPE=Release \
	-DREDUMPER_VERSION_BUILD=%version \
	-DCMAKE_CXX_COMPILER=clang++
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%_bindir/%name
%doc LICENSE README.md

%changelog
* Tue Dec 01 2026 Bogdan Boguslavskij <bogdanb@altlinux.org> 776-alt1
- Version b776.

* Tue Nov 10 2026 Bogdan Boguslavskij <bogdanb@altlinux.org> 772-alt1
- Version b772.
- Fix FTBFS with new version libstdc++.

* Tue Nov 03 2026 Bogdan Boguslavskij <bogdanb@altlinux.org> 770-alt1
- Version b770.

* Tue Oct 20 2026 Bogdan Boguslavskij <bogdanb@altlinux.org> 767-alt1
- Version b767.

* Tue Sep 22 2026 Bogdan Boguslavskij <bogdanb@altlinux.org> 752-alt1
- Version b752.

* Fri Sep 11 2026 Bogdan Boguslavskij <bogdanb@altlinux.org> 750-alt1
- Initial build for Sisyphus.

