%def_enable check

Name: fatresize
Version: 1.1.0
Release: alt1

Summary: The FAT16/FAT32 non-destructive resizer.
License: GPL-3.0-or-later
Group: File tools
Url: https://github.com/ya-mouse/fatresize

Source: %name-%version.tar.gz
# https://github.com/ya-mouse/fatresize/pull/42
Patch: fatresize-1.1.0-autoconf-2.72.patch
# Release builds of libparted do not export ped_assert.
Patch1: fatresize-1.1.0-libparted-debug.patch
Patch2: fatresize-1.1.0-resize-geometry.patch
Patch3: fatresize-1.1.0-partition-number.patch

BuildRequires: libparted-devel >= 2.4 libe2fs-devel
BuildRequires: docbook-to-man docbook-dtds OpenSP
%if_enabled check
BuildRequires: dosfstools parted
%endif

%description
The FAT16/FAT32 non-destructive resizer.

%prep
%setup
%patch -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1

%build
%add_optflags -funsigned-char
%autoreconf
%configure
%make_build

%install
%makeinstall_std

%if_enabled check
%check
export PATH="$PATH:/sbin:%_sbindir"
mkfs.fat -F 16 -s 4 -C volume.img $((112 * 1024))
truncate -s 160M disk.img
parted -s disk.img mklabel msdos mkpart primary fat16 1MiB 113MiB \
    mkpart primary fat16 121MiB 153MiB
dd if=volume.img of=disk.img bs=1M seek=1 conv=sparse,notrunc

./fatresize -f -s 96Mi volume.img
./fatresize -i volume.img | grep -Fx "Cur size: $((96 * 1024 * 1024))"
fsck.fat -n volume.img

./fatresize -f -n 1 -s 96Mi disk.img
./fatresize -i -n 1 disk.img | grep -Fx "Cur size: $((96 * 1024 * 1024))"
./fatresize -f -n 1 -s max disk.img
./fatresize -i -n 1 disk.img | grep -Fx "Cur size: $((120 * 1024 * 1024))"
%endif

%files
%doc AUTHORS ChangeLog README
%_sbindir/*
%_man1dir/%name.1.*

%changelog
* Thu Dec 24 2026 Anton Farygin <rider@altlinux.org> 1.1.0-alt1
- Updated to 1.1.0.
- Dropped the upstreamed libparted patch and rebased the Autoconf 2.72 fix.
- Fixed linking against libparted built without debugging support.
- Fixed partition selection and resizing of FAT volumes and disk images.
- Added resize tests using temporary FAT16 images.

* Mon May 19 2025 Oleg Solovyov <mcpain@altlinux.org> 1.0.3-alt14
- fix build with autoconf 2.72

* Thu Dec 05 2019 Slava Aseev <ptrnine@altlinux.org> 1.0.3-alt13
- Remove minimal partition size limitation (512 MiB)
- Fix getting device name

* Wed Oct 22 2014 Yuri N. Sedunov <aris@altlinux.org> 1.0.3-alt12.git20090730
- adapted for new libparted (based on debian patch)

* Mon Apr 15 2013 Dmitry V. Levin (QA) <qa_ldv@altlinux.org> 1.0.3-alt11.git20090730.qa1
- NMU: rebuilt for debuginfo.

* Thu Apr 01 2010 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 1.0.3-alt11.git20090730
- Version 1.0.3

* Sun Aug 10 2008 Led <led@altlinux.ru> 1.0.2-alt11
- fixed spec
- added %name-1.0.2-alt.patch

* Wed Aug 15 2007 Led <led@altlinux.ru> 1.0.2-alt10
- rebuild with libparted-1.8.so.8
- fixed License

* Mon May 14 2007 Led <led@altlinux.ru> 1.0.2-alt9
- rebuild with libparted-1.8.so.7

* Sun Mar 25 2007 Led <led@altlinux.ru> 1.0.2-alt8
- rebuild with libparted-1.8.so.6

* Mon Mar 19 2007 Led <led@altlinux.ru> 1.0.2-alt7
- rebuild with libparted-1.8.so.4
- added %name-1.0.2+libparted-1.8.3.patch

* Tue Jan 16 2007 Led <led@altlinux.ru> 1.0.2-alt6
- rebuild with libparted-1.8.so.2

* Mon Nov 27 2006 Led <led@altlinux.ru> 1.0.2-alt5
- rebuild with libparted-1.8.so.0
- added docs

* Wed Jul 05 2006 ALT QA Team Robot <qa-robot@altlinux.org> 1.0.2-alt4.1
- NMU: rebuild with libparted-1.7.so.1

* Tue Sep 20 2005 Kachalov Anton <mouse@altlinux.ru> 1.0.2-alt4
- LFS support

* Mon Sep 19 2005 Kachalov Anton <mouse@altlinux.ru> 1.0.2-alt3
- restore original partition geometry while resizing EVMS partition

* Thu Sep 15 2005 Kachalov Anton <mouse@altlinux.ru> 1.0.2-alt2
- added default name translation of EVMS partitions
- synced resize code with new cmd-line parted utility 1.6.24

* Wed Sep 07 2005 Kachalov Anton <mouse@altlinux.ru> 1.0.2-alt1
- tell k|M|G and ki|Mi|Gi suffixes
- proper filesystem information
- resize partition only for non-EVMS partitions

* Wed Apr 13 2005 Kachalov Anton <mouse@altlinux.ru> 1.0.1-alt1
- removed translation option: fix new geometry boundary

* Mon Apr 11 2005 Anton D. Kachalov <mouse@altlinux.org> 1.0-alt2
- added translating option

* Fri Apr 08 2005 Anton D. Kachalov <mouse@altlinux.org> 1.0-alt1
- first build
