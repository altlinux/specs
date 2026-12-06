%define _unpackaged_files_terminate_build 1

Name: btrfs-assistant
Version: 3.1.0
Summary: GUI management tool to make managing a Btrfs filesystem easier
Release: alt1
License: GPL-3.0
Group: Archiving/Backup
URL: https://gitlab.com/btrfs-assistant/btrfs-assistant
VCS: https://gitlab.com/btrfs-assistant/btrfs-assistant

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: desktop-file-utils
BuildRequires: gcc-c++
BuildRequires: libbtrfs-devel
BuildRequires: libappstream-glib
BuildRequires: qt6-base-devel
BuildRequires: qt6-tools-devel

%description
Btrfs Assistant is a GUI management tool to make managing a Btrfs filesystem easier.

The primary features it offers are:
* An easy to read overview of Btrfs metadata;
* A simple view of subvolumes with or without Snapper/Timeshift snapshots;
* Run and monitor scrub and balance operations;
* A pushbutton method for removing subvolumes;
* A management front-end for Snapper with enhanced restore functionality:
    * View, create and delete snapshots;
    * Restore snapshots in a variety of situations:
        * When the filesystem is mounted in a different distro;
        * When booted off a snapshot;
        * From a live ISO;
    * View, create, edit, remove Snapper configurations;
    * Browse snapshots and restore individual files;
    * Browse diffs of a single file across snapshot versions;
    * Manage Snapper systemd units;
* A front-end for Btrfs Maintenance:
    * Manage systemd units;
    * Easily manage configuration for defrag, balance and scrub settings.

%prep
%setup
# function invalidateFilter() is marked as deprecated in Qt 6.10
# all warnings are treated as errors, making compilation failed with Qt 6.10
sed -i '/target_compile_options/s/-Werror/-Wno-error/g' src/CMakeLists.txt

%build
%cmake
%cmake_build

%install
%cmakeinstall_std
%find_lang --without-mo --with-qt btrfsassistant

%check
desktop-file-validate %buildroot%_desktopdir/%name.desktop
appstream-util validate-relax --nonet %buildroot%_datadir/metainfo/%name.metainfo.xml

%files -f btrfsassistant.lang
%_bindir/%name
%_prefix/lib/%name
%_sysconfdir/%name.conf
%_desktopdir/%name.desktop
%_datadir/metainfo/%name.metainfo.xml
%_iconsdir/hicolor/scalable/apps/%name.svg
%_datadir/dbus-1/system.d/org.btrfsassistant.Helper1.conf
%_datadir/dbus-1/system-services/org.btrfsassistant.Helper1.service
%_unitdir/%name-helper.service
%_datadir/polkit-1/actions/org.btrfsassistant.policy
%_datadir/%name

%changelog
* Sun Dec 06 2026 Alexander Makeenkov <amakeenk@altlinux.org> 3.1.0-alt1
- Updated to version 3.1.0.

* Tue Oct 20 2026 Alexander Makeenkov <amakeenk@altlinux.org> 3.0.0-alt1
- Updated to version 3.0.0.

* Sat Oct 10 2026 Alexander Makeenkov <amakeenk@altlinux.org> 2.3.2-alt1
- Updated to version 2.3.2.

* Sun Sep 06 2026 Alexander Makeenkov <amakeenk@altlinux.org> 2.3.1-alt1
- Updated to version 2.3.1.
- Build with Russian translation.

* Thu Feb 05 2026 Alexander Makeenkov <amakeenk@altlinux.org> 2.2-alt3
- Fixed build with qt 6.10.

* Thu Jan 29 2026 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 2.2-alt2
- e2k build fix

* Wed Jul 16 2025 Alexander Makeenkov <amakeenk@altlinux.org> 2.2-alt1
- Updated to version 2.2.

* Wed May 29 2024 Anastasia Osmolovskaya <lola@altlinux.org> 2.1.1-alt1
- Updated to version 2.1.1.

* Mon May 13 2024 Anastasia Osmolovskaya <lola@altlinux.org> 2.1-alt1
- Updated to version 2.1.

* Sat Mar 16 2024 Alexander Makeenkov <amakeenk@altlinux.org> 2.0-alt1
- Updated to version 2.0.
- Built with qt6.

* Wed Jan 17 2024 Alexander Makeenkov <amakeenk@altlinux.org> 1.9-alt1
- Updated to version 1.9.

* Mon Dec 25 2023 Alexander Makeenkov <amakeenk@altlinux.org> 1.8-alt1
- Initial build for ALT.
