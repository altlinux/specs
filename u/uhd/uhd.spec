# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

# see https://bugzilla.altlinux.org/show_bug.cgi?id=10382
%define _localstatedir %_var

# Excess precision results in failing tests; force IEEE-754 compliance
%ifarch %ix86
%add_optflags -mfpmath=sse -msse2
%endif

Name: uhd
Version: 4.11.0.0
Release: alt3

Summary: The USRP(TM) (Universal Software Radio Peripheral) Hardware Driver
License: GPL-3.0-or-later
Group: Engineering
URL: https://uhd.ettus.com
VCS: https://github.com/EttusResearch/uhd

Source: %name-%version.tar
Source1: %name-limits.conf
# Download command firmware:
# uhd_images_downloader --types "(fpga|fw)_default" -i images
# Source2-url: https://github.com/EttusResearch/uhd/releases/download/v%version/uhd-images_%version.tar.xz
Source2: images.tar

Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: boost-interprocess-devel
BuildRequires: boost-asio-devel
BuildRequires: boost-context-devel
BuildRequires: boost-coroutine-devel
BuildRequires: boost-devel
BuildRequires: boost-program_options-devel
BuildRequires: boost-devel-headers
BuildRequires: boost-filesystem-devel
BuildRequires: boost-flyweight-devel
BuildRequires: boost-geometry-devel
BuildRequires: boost-graph-parallel-devel
BuildRequires: boost-interprocess-devel
BuildRequires: boost-locale-devel
BuildRequires: boost-lockfree-devel
BuildRequires: boost-log-devel
BuildRequires: boost-math-devel
BuildRequires: boost-mpi-devel
BuildRequires: boost-msm-devel
BuildRequires: boost-polygon-devel
BuildRequires: boost-python3-devel
BuildRequires: boost-signals-devel
BuildRequires: boost-wave-devel
BuildRequires: libusb-devel
BuildRequires: libncurses++-devel
BuildRequires: libncurses-devel
BuildRequires: libncursesw-devel
BuildRequires: libtic-devel
BuildRequires: libtinfo-devel
BuildRequires: libgps-devel
BuildRequires: libudev-devel
BuildRequires: libnumpy-py3-devel
BuildRequires: zlib-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-Cheetah
BuildRequires: python3-module-docutils
BuildRequires: python3-module-ruamel-yaml
BuildRequires: doxygen
BuildRequires: graphviz
BuildRequires: libpcap-devel
BuildRequires: python3-module-mako
BuildRequires: libprotobuf-devel
BuildRequires: libgrpc-devel
BuildRequires: grpc-plugins
BuildRequires: libre2-devel
BuildRequires: libcares-devel
BuildRequires: ctest
BuildRequires: python3-module-requests

Requires(pre): shadow-change
Requires(pre): shadow-check
Requires(pre): shadow-convert
Requires(pre): shadow-edit
Requires(pre): shadow-groups
Requires(pre): shadow-log
Requires(pre): shadow-submap
Requires(pre): shadow-utils
Requires: lib%name = %EVR
Requires: python3-module-%name = %EVR
Requires: python3-module-usrp_mpm = %EVR
Requires: %name-firmware = %EVR

%description
UHD is the free & open-source software driver and API for the Universal
Software Radio Peripheral (USRP(TM)) SDR platform, created and sold
by Ettus Research.  It supports all Ettus Research USRP(TM) hardware,
including all motherboards and daughterboards, and the combinations thereof.

%package firmware
Summary: Firmware files for the USRP(TM) Hardware Driver (UHD)
Group: Engineering
BuildArch: noarch

%description firmware
%summary.

%package -n lib%name
Group: Engineering
Summary: Libraries for the USRP(TM) Hardware Driver (UHD)

%description -n lib%name
%summary.

%package devel
Group: Development/Other
Summary: Development files for the USRP(TM) Hardware Driver (UHD)
Requires: lib%name = %EVR

%description devel
%summary.

%package doc
Group: Documentation
Summary: Documentation files for the USRP(TM) Hardware Driver (UHD)
BuildArch: noarch

%description doc
%summary.

%package tools
Group: Engineering
Summary: Tools for working with and/or debugging USRP(TM) devices
Requires: %name = %EVR

%description tools
%summary.

%package -n python3-module-%name
Group: Development/Python3
Summary: Python 3 API for %name
Requires: lib%name = %EVR
%add_python3_req_skip usrp_mpm.chips.ic_reg_maps.lmx2572_regs

%description -n python3-module-%name
%summary.

%package -n python3-module-usrp_mpm
Group: Development/Python3
Summary: Python 3 module for usrp (part %name)
Requires: lib%name = %EVR
%add_python3_req_skip usrp_mpm.libpyusrp_periphs
%add_python3_req_skip usrp_mpm.chips.ic_reg_maps.x4xx_rfdc_regmap

# self-provide from %python3_sitelibdir/uhd/libpyuhd.cpython-311.so
%add_python3_req_skip uhd.libpyuhd.paths

%add_python3_self_prov_path %buildroot%python3_sitelibdir/usrp_mpm/

%description -n python3-module-usrp_mpm
%summary.

%prep
%setup
%autopatch -p1

%python3_fix_shebang .

%build
pushd host
%cmake \
        %_cmake_skip_rpath \
        -DENABLE_GPSD=ON \
        -DENABLE_E300=ON \
        -DENABLE_PYTHON_API=ON \
        -DENABLE_PYMOD_UTILS=ON
%cmake_build
popd

%check
pushd host
%cmake_build --target test
popd

%install
pushd host
%cmake_install
popd

# Fix udev rules and use dynamic ACL management for device
%__subst 's/BUS==/SUBSYSTEM==/;s/SYSFS{/ATTRS{/;s/MODE:="0666"/MODE:="0660", ENV{ID_SOFTWARE_RADIO}="1"/' %buildroot%_libdir/uhd/utils/uhd-usrp.rules
mkdir -p %buildroot%_udevrulesdir
mv %buildroot%_libdir/uhd/utils/uhd-usrp.rules %buildroot%_udevrulesdir/10-usrp-uhd.rules

# Remove tests, examples binaries
rm -rf %buildroot%_libdir/uhd/{tests,examples}

# Move the utils stuff to libexec dir
mkdir -p %buildroot%_libexecdir/uhd
mv %buildroot%_libdir/uhd/utils/* %buildroot%_libexecdir/uhd

# Package base docs to base package
mkdir _tmpdoc
mv %buildroot%_docdir/%name/{LICENSE,README.md} _tmpdoc

install -m 644 -D %SOURCE1 %buildroot%_sysconfdir/security/limits.d/99-usrp.conf

# firmware
tar -xf %SOURCE2 -C %buildroot%_datadir/uhd/

# remove win stuff
rm -rf %buildroot%_datadir/uhd/images/winusb_driver

# convert hardlinks to symlinks (to not package the file twice)
pushd %buildroot%_bindir
for f in uhd_images_downloader usrp2_card_burner
do
  unlink $f
  ln -s ../..%_libexecdir/uhd/${f}.py $f
done
popd

# tools
install -Dpm 0755 tools/usrp_x3xx_fpga_jtag_programmer.sh %buildroot%_bindir/usrp_x3xx_fpga_jtag_programmer.sh

%files
%exclude %_datadir/uhd/images
%doc _tmpdoc/*
%_bindir/*
#exclude %_bindir/aurora_bist_test.py
#exclude %_bindir/e320_bist
#exclude %_bindir/usrp_update_fs
%exclude %_bindir/usrp_x3xx_fpga_jtag_programmer.sh
%_udevrulesdir/10-usrp-uhd.rules
%config(noreplace) %_sysconfdir/security/limits.d/*.conf
%_libexecdir/uhd
%_man1dir/*.1*
%_datadir/uhd

%files -n lib%name
%_libdir/lib*.so.*

%files firmware
%_datadir/uhd/images

%files devel
%_includedir/*
%_libdir/lib*.so
%_cmakedir/%name
%_pkgconfigdir/*.pc

%files doc
%doc %_docdir/%name

%files tools
%doc tools/README.md
#_bindir/aurora_bist_test.py
#_bindir/e320_bist
#_bindir/usrp_update_fs
%_bindir/usrp_x3xx_fpga_jtag_programmer.sh

%files -n python3-module-%name
%python3_sitelibdir/%name/

%files -n python3-module-usrp_mpm
%python3_sitelibdir/usrp_mpm/

%changelog
* Tue Dec 08 2026 Valery Zabrovsky <brow@altlinux.org> 4.11.0.0-alt3
- Fix build with DPDK 26.11.
- i586: Use SSE2 flags instead of -ffloat-store.

* Sun Dec 06 2026 Anton Midyukov <antohami@altlinux.org> 4.11.0.0-alt2
- Rebuild without dpdk.

* Wed Oct 14 2026 Valery Zabrovsky <brow@altlinux.org> 4.11.0.0-alt1
- New version 4.11.0.0.
- Update summaries and descriptions.
- Fix failing tests and drop ExcludeArch.

* Mon Jul 27 2026 Valery Zabrovsky <brow@altlinux.org> 4.10.0.0-alt3
- Fix the fix for generated CMake config.
  + The Boost components list was not actually exported.
- Minor spec cleanup.

* Thu Jul 23 2026 Valery Zabrovsky <brow@altlinux.org> 4.10.0.0-alt2
- Fix generated CMake config to match Boost headers.
- Spec: add URL and VCS tags.

* Tue Jun 23 2026 Anton Midyukov <antohami@altlinux.org> 4.10.0.0-alt1
- New version 4.10.0.0.

* Tue Oct 14 2025 Anton Midyukov <antohami@altlinux.org> 4.9.0.1-alt1
- New version 4.9.0.1.

* Wed May 21 2025 Anton Midyukov <antohami@altlinux.org> 4.8.0.0-alt1
- New version 4.8.0.0.

* Sun Aug 11 2024 Anton Midyukov <antohami@altlinux.org> 4.7.0.0-alt1
- New version 4.7.0.0.

* Sat May 04 2024 Anton Midyukov <antohami@altlinux.org> 4.6.0.0-alt2
- fix compilation with boost 1.85
- convert License to SPDX

* Thu Apr 11 2024 Alexey Shabalin <shaba@altlinux.org> 4.6.0.0-alt1
- NMU: 4.6.0.0
- fix build with DPDK 23.11 LTS

* Thu Aug 17 2023 Daniel Zagaynov <kotopesutility@altlinux.org> 4.4.0.0-alt3.1
- NMU: ingored unmet dependency

* Tue Jul 25 2023 Alexey Shabalin <shaba@altlinux.org> 4.4.0.0-alt3
- fix build with DPDK v22.11 LTS

* Fri Jun 23 2023 Anton Midyukov <antohami@altlinux.org> 4.4.0.0-alt2
- fix build with gcc13

* Thu Jun 15 2023 Anton Midyukov <antohami@altlinux.org> 4.4.0.0-alt1
- New version 4.4.0.0.

* Sat Jan 28 2023 Anton Midyukov <antohami@altlinux.org> 4.3.0.0-alt1
- new version 4.3.0.0
- disable -march=native on ppc64le to fix build

* Sun Nov 13 2022 Daniel Zagaynov <kotopesutility@altlinux.org> 4.1.0.3-alt1.1
- NMU: used %%add_python3_self_prov_path macro to skip self-provides from dependencies.

* Thu Sep 23 2021 Anton Midyukov <antohami@altlinux.org> 4.1.0.3-alt1
- New version 4.1.0.3
- New subpackages: lib%name, python3-module-usrp_mpm
- ExcludeArch: %ix86 %arm

* Sat Jul 03 2021 Anton Midyukov <antohami@altlinux.org> 4.1.0.0-alt1
- New version 4.1.0.0

* Sun May 30 2021 Arseny Maslennikov <arseny@altlinux.org> 3.15.0.0-alt6.1
- NMU: spec: adapted to new cmake macros.

* Wed May 19 2021 Anton Midyukov <antohami@altlinux.org> 3.15.0.0-alt6
- Drop requires tkinter

* Tue May 11 2021 Aleksei Nikiforov <darktemplar@altlinux.org> 3.15.0.0-alt5
- Rebuilt with boost-1.76.0.

* Mon Sep 07 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 3.15.0.0-alt4
- Rebuilt without neon on armh.

* Thu Jun 11 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 3.15.0.0-alt3
- Rebuilt with boost-1.73.0.

* Mon Mar 16 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 3.15.0.0-alt2
- Fixed build with numpy.

* Sat Jan 11 2020 Anton Midyukov <antohami@altlinux.org> 3.15.0.0-alt1
- New version 3.15.0.0

* Wed Dec 25 2019 Anton Midyukov <antohami@altlinux.org> 3.14.1.1-alt3
- fix python3 shebang and syntax for utils
- fix Group

* Tue Dec 03 2019 Aleksei Nikiforov <darktemplar@altlinux.org> 3.14.1.1-alt2
- Fixed shebang for installed scripts.
- Rebuilt with boost-1.71.0.

* Sat Oct 19 2019 Anton Midyukov <antohami@altlinux.org> 3.14.1.1-alt1.1
- fix shebang for setup.py

* Thu Oct 17 2019 Anton Midyukov <antohami@altlinux.org> 3.14.1.1-alt1
- New version 3.14.1.1
- fix Url
- switch to python 3 (thanks Aleksey Borisenkov)

* Sat Sep 21 2019 Anton Midyukov <antohami@altlinux.org> 3.13.0.2-alt5
- add BuildRequires: python-module-setuptools (Fix FTBFS)

* Tue Apr 09 2019 Anton Midyukov <antohami@altlinux.org> 3.13.0.2-alt4
- update buildrequires

* Sun Jan 20 2019 Anton Midyukov <antohami@altlinux.org> 3.13.0.2-alt3
- rebuild with new wireshark-devel (fix FTBFS)

* Tue Jan 01 2019 Anton Midyukov <antohami@altlinux.org> 3.13.0.2-alt2
- Update firmaware (Closes: 35831)
- Enable Python API

* Sat Dec 29 2018 Anton Midyukov <antohami@altlinux.org> 3.13.0.2-alt1
- New version 3.13.0.2

* Fri Aug 31 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 3.11.0.0-alt5
- NMU: updated build dependencies.

* Thu Aug 09 2018 Anton Farygin <rider@altlinux.ru> 3.11.0.0-alt4
- build for aarch64

* Wed Jun 06 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 3.11.0.0-alt3
- NMU: rebuilt with boost-1.67.0.

* Fri Mar 30 2018 Anton Midyukov <antohami@altlinux.org> 3.11.0.0-alt2
- Fix buildrequires

* Sun Mar 18 2018 Anton Midyukov <antohami@altlinux.org> 3.11.0.0-alt1
- new version 3.11.0.0

* Sun Oct 22 2017 Anton Midyukov <antohami@altlinux.org> 3.10.2.0-alt1
- Initial build ALT Sisyphus.
