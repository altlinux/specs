%define _unpackaged_files_terminate_build 1
%def_with check
%if "%_host_cpu" == "x86_64" || "%_host_cpu" == "aarch64"
%def_with vmcheck
%else
%def_without vmcheck
%endif

%define _common_libdir %prefix/lib
%define _common_libexecdir %prefix/libexec

%filter_from_requires /^\/usr\/lib\/systemd\/systemd$/d
%filter_from_requires /^systemd$/d

Name: alterator-kopidel
Version: 1.1.11
Release: alt1

Summary: Creating a bootable image that copies the file system
License: GPL-3.0-or-later
Group: System/Configuration/Other
Url: https://www.altlinux.org/Alterator-kopidel
Vcs: https://altlinux.space/ALTLinux/alterator-kopidel.git
BuildArch: noarch

Source: %name-%version.tar

Requires: alterator
Requires: alterator-setup
Requires: alterator-hostname
Requires: alterator-sh-functions
Requires: alterator-l10n
Requires: rsync
Requires: xz
Requires: grub-common
Requires: mtools
Requires: squashfs-tools
Requires: make-initrd
Requires: make-initrd-bootchain
Requires: make-initrd-plymouth
Requires: alt-uefi-certs

Requires: dmsetup
Requires: dosfstools
Requires: e2fsprogs
Requires: parted
Requires: udev

Requires: alterator-vm
Requires: alterator-grub
Requires: libevms
Requires: installer-alterator-fs >= 1.0.0
Requires: installer-common-scripts
Requires: installer-common-functions
Requires: installer-alterator-pkg-backend
Requires: installer-scripts-remount-stage2
Requires: console-scripts
Requires: kbd

BuildRequires(pre): rpm-macros-alterator
%ifarch %e2k
BuildRequires: guile20-devel libguile20-devel
%else
BuildRequires: guile22-devel
%endif
BuildRequires: alterator-fbi
BuildRequires: gettext-tools
%if_with check
BuildRequires: acl
BuildRequires: attr
BuildRequires: bats
BuildRequires: openssh-common
BuildRequires: /proc
BuildRequires: /dev
BuildRequires: shellcheck
BuildRequires: alterator
BuildRequires: make-initrd
BuildRequires: make-initrd-bootchain
BuildRequires: make-initrd-plymouth

%if_with vmcheck
BuildRequires: installer-common-base-stage2
BuildRequires: alterator-setup
BuildRequires: alterator-hostname
BuildRequires(pre): rpm-build-vm
BuildRequires(pre): rpm-build-vm-createimage
BuildRequires: /dev/kvm
%if "%_host_cpu" == "x86_64"
BuildRequires: qemu-system-x86-core
BuildRequires: edk2-ovmf
%endif
%if "%_host_cpu" == "aarch64"
BuildRequires: qemu-system-aarch64-core
BuildRequires: edk2-aarch64
%endif
BuildRequires: shadow-utils
BuildRequires: alterator-sh-functions
BuildRequires: rsync
BuildRequires: xz
BuildRequires: grub-common
%if "%_host_cpu" == "x86_64"
BuildRequires: grub-pc
%endif
BuildRequires: grub-efi
BuildRequires: mtools
BuildRequires: squashfs-tools
BuildRequires: alt-uefi-certs
BuildRequires: dmsetup
BuildRequires: dosfstools
BuildRequires: e2fsprogs
BuildRequires: parted
BuildRequires: udev
BuildRequires: alterator-vm
BuildRequires: alterator-grub
BuildRequires: libevms
BuildRequires: installer-alterator-fs >= 1.0.0
BuildRequires: installer-common-scripts
BuildRequires: installer-common-functions
BuildRequires: installer-alterator-pkg-backend
BuildRequires: installer-scripts-remount-stage2
BuildRequires: systemd
BuildRequires: console-scripts
BuildRequires: kbd
%endif
%endif

%description
If you want to make a complete copy of the file system and install
it on other machines, then you have found what you were looking for!

%prep
%setup -q

%build
%make_build

%install
%makeinstall \
	common_libdir=%buildroot%_common_libdir \
	common_libexecdir=%buildroot%_common_libexecdir \
#

%check
%make check-po
%make test
%make shellcheck
%if_with vmcheck
tests/vm/vmcheck.sh "%_specdir/%name.spec" "%_sourcedir/%name-%version.tar"
%endif

%post
%post_service alteratord

%files
%doc data/installer/LICENSE
%_alterator_backend3dir/kopidel
%_alterator_datadir/applications/kopidel.desktop
%lang(kk) %_datadir/locale/kk/LC_MESSAGES/alterator-kopidel.mo
%lang(ru) %_datadir/locale/ru/LC_MESSAGES/alterator-kopidel.mo
%lang(mhr_RU) %_datadir/locale/mhr_RU/LC_MESSAGES/alterator-kopidel.mo
%_datadir/alterator-kopidel/
%_datadir/alterator/ui/kopidel/
%_sbindir/kopidel
%_sysconfdir/bash_completion.d/alterator-kopidel
%_common_libdir/alterator-kopidel/
%_common_libexecdir/alterator-kopidel/
%_localstatedir/alterator-kopidel/

%changelog
* Fri Dec 18 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.11-alt1
- Fix image creation when the working directory
  path contains spaces (Closes: 61929).

* Mon Dec 07 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.10-alt1
- Preserve ACLs and extended attributes when copying and deploying systems.
- Generate a unique machine ID for each deployed system.
- Reject target drives backing mounted volumes, active swap devices
  or active swap files before repartitioning.
- Reject multiple build targets on the command line.
- Exclude FAT filesystems from the working directory list and handle
  paths containing spaces or backslashes in the CLI and Alterator.
- Estimate archive size with tar using the same metadata and exclusions
  as the copy. Accept size estimates when files change during the scan
  and report estimation failures when listing targets.
- Reserve space for RAW images on Btrfs before partitioning.
- Stop deployment if EVMS rejects the disk profile. Report when a single
  target disk is too small, including with the lsblk version in p11.
- Diagnose directories passed as file exclusion lists.
- Honor the CLI locale and use the Alterator request language
  for build step titles and exclusion list errors.
- Document the alterator-setup dependency.
- Drop RPM requirements on systemd and /usr/lib/systemd/systemd
  to fix package resolution when building p11 Workstation images.

* Sat Nov 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.9-alt1
- Fix FTBFS on p11 with gettext-tools 0.21 by normalizing the POT header
  and validating printf placeholders with c-format.

* Sat Nov 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.8-alt1
- Keep the source computer name by default in the CLI and GUI.
- Show the source computer name when preservation is enabled.
- Separate the file exclusions, copy options and hostname settings.

* Fri Nov 27 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.7-alt1
- Use a dedicated installer without graphics, VNC or language
  selection for automatic image deployment (antohami@).
- Use installer-common-scripts and installer-alterator-pkg-backend.
- Create required APT directories when they are excluded
  from the copied system.
- Add a regression test for installer cleanup with Kopidel installed.
- Support booting Kopidel IMG files through Ventoy.
- Show image deployment progress on the installer console.
- Allow key-based SSH access for remote diagnostics in instdebug mode.
- Assign hostnames from a template during standard and OEM deployments.
  + Default to alt-{mac} and allow overrides in the GUI and CLI.
  + Explain invalid templates and reject those that can yield IPv4 addresses.
  + Check the hostname backend before building an image.
- Move Kopidel translation catalogs from alterator-l10n into the package.
- Update the Kazakh and Russian translations.

* Sun Oct 11 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.6-alt1
- Fix a build from the GUI erasing a chosen directory that is not
  named alterator-kopidel-workdir.
- Fix a build erasing the installer on another drive whose image
  a previous build left mounted, and tell why the build stops then.
- Fail the build instead of reporting a finished image when the
  partitions of the image cannot be mounted, the installer image or
  the image file cannot be written in full, or the root of the image
  has no UUID to boot from.
- Fix the image running out of space half way through the build:
  formatting gave back the space reserved for it.
- Refuse to start a build when no GRUB is installed, instead of
  failing at the end after the whole system has been copied.
- Fix the last path of a custom list of ignored files going into
  the image when the list does not end with a newline.
- Fix the target lists of the GUI sized with the default list of
  ignored files instead of the chosen one.
- Fix sizing an uncompressed image counting /mnt and /media in and
  hanging on a network file system mounted there.
- Fix the target lists of the GUI staying empty when a mount point
  or a line of the list of ignored files holds a double quote.
- Show why a custom list of ignored files is not usable.
- Show in the GUI why the working directory cannot be prepared.
- Stop offering the working directory of a running build.
- Fix the compression checkbox of the GUI getting cleared and locked
  when no working directory fits a compressed build.
- Fix the partition profile of the installer for btrfs subvolumes
  named with a quote or a backslash and mount points with a space.
- Wait for all the processes of a stopped build before unmounting
  the image, and leave it mounted if one of them survives.
- Fix a build failed on a full disk leaving the image mounted, and
  let kopidel -s umount_razlivochniy unmount it on such a disk.
- Fix kopidel -s running the step to its end and reporting success
  when stopped by a signal.
- Clear what a previous build left in the working directory before
  a full build from the command line too.
- Keep the log of the installer packages in the working directory
  instead of /tmp.

* Thu Oct 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.5-alt1
- Ask before formatting the chosen external drive.
- Recalculate the targets when compression is toggled, since a
  compressed build needs a different amount of space.
- Stop offering the drive and the image of a running build as targets.
- Offer partitions mounted with errors=remount-ro as working
  directories, and keep autofs mount points out of the list.
- Show the external drives without the escapes of lsblk (Closes: 60825).
- Catch the unreplaced EFI device placeholder before installing GRUB.
- Fix an external drive build from the GUI leaving /image/Metadata in
  the system root and in every machine installed from the image.
- Fix a build copying the system with the ignored-files list of
  another kopidel run or of a target list refresh in the GUI.
- Fix a relative working directory or -X path failing the build.
- Fix kopidel hanging at full CPU on -X or -s given without a value.
- Fix the test of the compressed image failing at random.

* Mon Sep 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.4-alt1
- Refuse a build that has no target instead of reporting
  a finished image (Closes: 56597).
- Fix the format warning and the compression checkbox describing
  the previous target after switching tabs (Closes: 56644).
- Stop the build when the external drive cannot be unmounted or
  repartitioned, instead of laying the image into its old partitions.
- Refuse to start a build, or a single step, while another build
  is running.
- Fix a running build copying the files it was told to leave out
  when the ignored-files list is checked or the targets are refreshed.
- Take the branding of the machine into the installer image
  instead of the Alt Kworkstation one.
- Fix partitions of the installed system left too small for their files:
  a btrfs root listed after /home in fstab, or one du could not measure.
- Size the targets in the lists the way the image is sized, so a
  listed target no longer runs out of space halfway through a build.
- Keep a drive the previous build failed on in the list of targets.
- Fix the window staying locked on an unusable list of ignored files.
- Fix the bash completion of kopidel.
- Fix the bug reference in the 1.1.3-alt1 entry, which girar
  did not recognise.

* Sun Sep 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.3-alt1
- Require installer-common-functions explicitly
  (thx antohami@; Closes: 60553).
- Fix the OEM mode leaving the human users and their home directories
  on the machine; a home that cannot be removed without taking
  somebody else's data along now fails the installation.
- Reserve room for the bootloader in a compressed image:
  a very small one could leave none for it.
- Fix the build ending well after grub-install has failed.
- Fix a failed file system copy or archive passing for a finished image.
- Add a plain progress bar for the terminals that cannot take a live one.
- Require xz, the archiver the compression is done with.
- Add more KVM tests of the image build and installation,
  and run them on aarch64 as well.

* Thu Jul 16 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.2-alt1
- Fix the image build failing with "Module ub not found"
  on machines that have a USB drive attached.
- Never finish with a broken, unbootable image: a failed
  build step now stops the build and its reason is shown.
- Report a build failure in a popup without freezing the
  window, keeping the form locked and the progress bar
  alive while a build runs.
- Show live progress while the initrd is built, instead of
  a bar that sat still long enough to look like a hang.
- Check that everything the build needs is installed before
  it starts, and list what is missing instead of failing
  halfway through.
- Include the installer packages' dependencies in the image:
  without them the installer failed to start and the
  installed system was left with no bootloader.
- Stop reporting a false failure at the end of a build
  onto an external drive.
- Clean up the image devices of a failed build so they no
  longer appear as available working directories.
- Power off the machine once an automatic installation is over.
- Make the installer image smaller by dropping the X11 and
  Qt packages from it.
- Pick the custom ignored-files list with a file dialog or type
  it by hand, check its content and show the check result right
  in the form, with a popup for a failure reason too long for it.
- Rework the form layout: choose the target mode with tabs,
  group the settings shared by both modes, explain the options
  with tooltips and mark the format warning with an icon.

* Tue Mar 31 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.1-alt1
- spec: Update Vcs tag.
- create_squashfs_altinst: Log rsync output via expected_percentage_handler.
- test: Add tests for percentage-handlers, check-incoming-parameters, steps helpers, variables, CLI.
- create_disk_partition_info: Log lsblk, blkid and vm-profile to build.log.
- kopidel-local: Derive project root from script location instead of git.
- create_disk_partition_info: Sort plain partitions before LVM (Closes: 56560).
- lib/percentage-handlers: Fix typo in progress reporting.
- create_copied_fs: Write archived file list to a separate log.
- Restructure project documentation.

* Fri Mar 27 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.1.0-alt1
- Fix rsync stderr handling in squashfs image creation.
- Fix swapped efi/efiremovable conditions in create_install_scripts.
- Add full LVM support (Closes: 56560, 56000).
- Change the vm profile name from workstation to kopidel.
- Remove unused data/grub-efi.cfg.
- Redesign install_grub step with using grub-efi-install with fall
  back to grub-install for EFI when grub-efi-install is absent.
- Fix broken exdrive validation in fast_check_in_exdrive.
- Fix missing $ on avoided_mount_flag variable in workdirs-list.sh.

* Fri Feb 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.0.7-alt1
- Add new installer-common-base-stage2 to the squashfs packages.

* Mon Oct 20 2025 Ajrat Makhmutov <rauty@altlinux.org> 1.0.6-alt1
- CLI: Disable debug output.
- Wait until all the queued udev events are processed for the dev in use only.

* Sun Oct 19 2025 Ajrat Makhmutov <rauty@altlinux.org> 1.0.5-alt1
- CLI: Specify that the -s, --step flag is for testing only (Closes: 56014).

* Fri Oct 17 2025 Ajrat Makhmutov <rauty@altlinux.org> 1.0.4-alt1
- Speed up the search for ignored files
  when using regular expressions (Closes: 55999).

* Sat Oct 11 2025 Ajrat Makhmutov <rauty@altlinux.org> 1.0.3-alt1
- Fix not ignoring regular expressions from
  the default-ignored-files.txt (Closes: 56016).
- UI: Fix the compression warning when switching
  to another image creating method (Closes: 55998).
- libexec/check-fs-features.sh: Remove ntfs from BAD_FS (Closes: 55997).
- Add the ability to run the kopidel from a regular user (Closes: 55996).
- Add the restart of the alteratord service after installation.

* Sat Aug 30 2025 Ajrat Makhmutov <rauty@altlinux.org> 1.0.2-alt1
- CLI: Fix /image/Metadata directory creation for external drives.
- CLI: Implement Ctrl+C interrupt handling.
- CLI: Fix various typos.
- Add shellcheck static analysis.

* Wed Aug 27 2025 Ajrat Makhmutov <rauty@altlinux.org> 1.0.1-alt1
- Don't ignore regular files in user home directories by default.
- Add POSIX Extended regex type support to the list of ignored files.
- Remove references in descriptions about iso.
- Fix the non-use of the specified ignored list when calculating
  the minimal size of the partitions in the vm-profile.scm.
- CLI: add check for running as root.
- CLI: fix the non-use of the specified ignored list when
  calculating list of the available workdirs and exdrives.
- CLI: add translated outputs and remove unnecessary
  entries when updating the list of ignored files.
- CLI: fix an issue with errors before displaying the progress bar.
- Tests: add the build.log output if failed.
- Add the sbin/kopidel wrapper for using CLI from the git repo.

* Wed Jul 23 2025 Ajrat Makhmutov <rauty@altlinux.org> 1.0.0-alt1
- Create the razlivochniy.img instead of iso.
- Add the ability to create razlivochniy external storage
  devices (such as flash drives) instead of images.
- Create the hybrid bootable image if it is possible.
- For UEFI bootable image install only grub efi or efi removable.
- Add support for creating an image on file systems without
  the support of access rights and symbolic links (closes: 54050).
- Update the UI:
  + Change comboboxes to listboxes.
  + Add a button that updates ignored files.
  + Add the terminate building buitton.
  + Add asynchronous updating of the list of
    work directorsand external devices.
  + Add a warning for exdrive target about formatting.
  + Add a button to update the list of targets.
  + Add an update targets list when you toggle the target checkboxes.
  + Add 3 check states for the list of ignored files:
    Orange: not verified, green: verified, red: verification failed.
- CLI: don't require workdir or exdrive when only listing possible options.
- Remove the runtime dependency of alterator-preinstall.
- Stop displaying unnecessary information in the CLI.
- Add Vcs tag to the spec file.
- Update Url tag in the spec file.
- Move the executable .sh scripts from lib to the libexec.
- Add tests for the step of creating information about system partitions.

* Wed May 14 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.1.3-alt1
- Add a working directory check to the CLI.
- Fix create_disk_partition_info for BTRFS only subvolume setup.
- Stop using stdbuf to handle steps stdout.
- Add support for translating the menuentry in grub.

* Thu Apr 24 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.1.2-alt1
- Fix GUI arguments pass to steps executed via stdbuf.

* Sat Apr 05 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.1.1-alt1
- Create smaller partitions first (closes: 53632).
- Add regular expression support to package names for the squashfs image.
- Add less to squashfs packages.
- Add libproc2_1 to squashfs packages.

* Wed Apr 02 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.1.0-alt1
- Add CLI progress bar.
- Add --step flag to CLI.
- Ignore the exfat partitions when creating the vm-profile.scm.
- Add libsysfs2 to the squashfs image (closes: 53697).
- Ignore partitions which are not listed in the
  /etc/fstab when creating the vm-profile.scm.
- Add preinstall.d/00-cp-diskinfo.sh cleanup.
- Add X-Alterator-UI=qt to the desktop file (closes: 53477).

* Wed Feb 19 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.0.4-alt1
- Ignore all NFS when copying (thx protvin@).

* Mon Jan 20 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.0.3-alt1
- Add support for the new install2-init path.
- Remove dependency on installer-feature-alterator-setup-stage2.
- Clarify the license in the spec file.

* Sun Dec 22 2024 Ajrat Makhmutov <rauty@altlinux.org> 0.0.2-alt1
- Fix the creation of a workdir for the first use.

* Sat Dec 21 2024 Ajrat Makhmutov <rauty@altlinux.org> 0.0.1-alt1
- The first version of the new alterator module!
