
Summary: A suite of tools for manipulating the metadata of the dm-thin device-mapper target.
Name: thin-provisioning-tools
Version: 1.3.4
Release: alt1
License: GPLv3+
Group: System/Base
Url: https://github.com/device-mapper-utils/thin-provisioning-tools
Vcs: https://github.com/device-mapper-utils/thin-provisioning-tools.git
Source: %name-%version.tar
Patch: %name-%version-%release.patch

# add provides for RH compat
Provides: device-mapper-persistent-data = %EVR

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust
BuildRequires: clang clang-devel
BuildRequires: libdevmapper-devel libudev-devel

%description
thin-provisioning-tools contains check,dump,restore,repair,rmap
and metadata_size tools to manage device-mapper thin provisioning
target metadata devices; cache check,dump,metadata_size,restore
and repair tools to manage device-mapper cache metadata devices
are included and era check, dump, restore and invalidate to manage
snapshot eras

%prep
%setup
%patch -p1
%rust_prep

%build
%rust_build

%install
%makeinstall_std STRIP=true MANDIR=%_mandir BINDIR=%buildroot%_sbindir

%check
%rust_test

%files
%doc COPYING README.md
%_man8dir/*
%_sbindir/*

%changelog
* Fri Nov 27 2026 Alexey Shabalin <shaba@altlinux.org> 1.3.4-alt1
- New version 1.3.4.

* Tue Nov 25 2025 Alexey Shabalin <shaba@altlinux.org> 1.3.1-alt1
- New version 1.3.1.

* Thu Oct 16 2025 Alexey Shabalin <shaba@altlinux.org> 1.2.2-alt1
- New version 1.2.2.

* Wed Jun 25 2025 Alexey Shabalin <shaba@altlinux.org> 1.2.0-alt1
- New version 1.2.0.

* Tue Nov 05 2024 Alexey Shabalin <shaba@altlinux.org> 1.1.0-alt1
- 1.1.0

* Wed Aug 04 2021 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 0.9.0-alt2
- Fixed Elbrus build

* Thu Sep 10 2020 Andrew A. Vasilyev <andy@altlinux.org> 0.9.0-alt1
- 0.9.0

* Mon Jul 08 2019 Alexey Shabalin <shaba@altlinux.org> 0.8.5-alt1
- 0.8.5

* Wed May 15 2019 Alexey Shabalin <shaba@altlinux.org> 0.8.1-alt1
- 0.8.1

* Fri Aug 24 2018 Alexey Shabalin <shaba@altlinux.org> 0.7.6-alt1
- 0.7.6

* Tue Jan 09 2018 Alexey Shabalin <shaba@altlinux.ru> 0.7.5-alt1
- 0.7.5

* Thu Jul 13 2017 Alexey Shabalin <shaba@altlinux.ru> 0.7.0-alt1
- 0.7.0

* Fri Dec 30 2016 Alexey Shabalin <shaba@altlinux.ru> 0.6.3-alt1
- 0.6.3

* Thu Jul 07 2016 Alexey Shabalin <shaba@altlinux.ru> 0.6.2-alt1
- 0.6.2

* Mon Jun 20 2016 Alexey Shabalin <shaba@altlinux.ru> 0.6.1-alt1
- 0.6.1

* Thu Sep 10 2015 Alexey Shabalin <shaba@altlinux.ru> 0.5.6-alt1
- 0.5.6

* Fri Jul 17 2015 Alexey Shabalin <shaba@altlinux.ru> 0.5.3-alt1
- Initial build
