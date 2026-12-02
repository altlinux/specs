%define _unpackaged_files_terminate_build 1

Name: bootloader-utils
Version: 0.6.0
Release: alt1

Summary: Bootloader utilities
License: GPL-2.0-or-later
Group: System/Base
BuildArch: noarch

Source: %name-%version-%release.tar

Requires: make-initrd >= 2.61.0-alt2

%description
This package contains utilities used to manipulate bootloaders.

%prep
%setup -n %name-%version-%release

%build
%make_build

%install
%makeinstall
mkdir -p %buildroot/%_rpmlibdir
install -pD -m755 10-kernel-boot-setup.filetrigger %buildroot/%_rpmlibdir/10-kernel-boot-setup.filetrigger

mkdir -p %buildroot/%_sysconfdir/sysconfig
sed -e 's|@SBINDIR@|%_sbindir|g' sysconfig/installkernel.in \
	> %buildroot/%_sysconfdir/sysconfig/installkernel

install -d %buildroot/%_prefix/lib/kernel/install.conf.d
install -p -m644 sysconfig/kernel-install/05-altlinux-initrd_generator.conf \
        sysconfig/kernel-install/10-altlinux-layout.conf \
        %buildroot/%_prefix/lib/kernel/install.conf.d/
install -d %buildroot/%_datadir/bootloader-utils/kernel-install
install -p -m644 sysconfig/kernel-install/bls.conf \
        sysconfig/kernel-install/dracut.conf \
        %buildroot/%_datadir/bootloader-utils/kernel-install/

install -pD -m755 control/kernel-install-layout \
        %buildroot/%_controldir/kernel-install-layout
install -pD -m755 control/kernel-install-initrd-generator \
        %buildroot/%_controldir/kernel-install-initrd-generator

install -d %buildroot/%_sysconfdir/kernel/install.conf.d
install -p -m644 sysconfig/kernel-install/90-local.conf \
        %buildroot/%_sysconfdir/kernel/install.conf.d/
ln -s %_datadir/bootloader-utils/kernel-install/dracut.conf \
        %buildroot/%_sysconfdir/kernel/install.conf.d/05-altlinux-initrd_generator.conf
ln -s %_datadir/bootloader-utils/kernel-install/bls.conf \
        %buildroot/%_sysconfdir/kernel/install.conf.d/10-altlinux-layout.conf

%pre
[ $1 -gt 1 ] || exit 0
f=/etc/sysconfig/installkernel
rm -f $f.install
[ ! -f $f ] || exit 0
if [ -f $f.rpmsave ]; then
  cp -a $f.rpmsave $f.install
else
  cat >&2 <<EOF
Neither $f nor $f.rpmsave
exists, no way to find out whether this system was configured to use make-initrd
or mkinitrd by default.  This update implements the first scenario.  If this is
not the case, please edit $f after update.
EOF
fi

%post
[ $1 -gt 1 ] || exit 0
f=/etc/sysconfig/installkernel
[ -f $f.install ] || exit 0
cp -a $f $f.rpmnew 2> /dev/null ||:
mv $f.install $f

%files
%config(noreplace) %_sysconfdir/sysconfig/installkernel
%_sbindir/installkernel
%_controldir/kernel-install-layout
%_controldir/kernel-install-initrd-generator
%ghost %config(missingok,noreplace) %_sysconfdir/kernel/install.conf.d/05-altlinux-initrd_generator.conf
%ghost %config(missingok,noreplace) %_sysconfdir/kernel/install.conf.d/10-altlinux-layout.conf
%config(noreplace) %_sysconfdir/kernel/install.conf.d/90-local.conf
%_prefix/lib/kernel/install.conf.d/05-altlinux-initrd_generator.conf
%_prefix/lib/kernel/install.conf.d/10-altlinux-layout.conf
%dir %_datadir/bootloader-utils
%dir %_datadir/bootloader-utils/kernel-install
%_datadir/bootloader-utils/kernel-install/bls.conf
%_datadir/bootloader-utils/kernel-install/dracut.conf
%dir %_prefix/lib/bootloader-utils
%_prefix/lib/bootloader-utils/kernel-boot-files
%_prefix/lib/bootloader-utils/functions
%_prefix/lib/bootloader-utils/kernel-install-control
%_prefix/lib/kernel/install.d/85-altlinux-boot.install
%_rpmlibdir/*.filetrigger

%changelog
* Wed Nov 25 2026 Egor Ignatov <egori@altlinux.org> 0.6.0-alt1
- Rename boot_kernel.filetrigger to 10-kernel-boot-setup.filetrigger
- Switch to kernel-install(8) by default, retaining support for systems without it:
  + 10-kernel-boot-setup.filetrigger: use kernel-install unless KERNEL_INSTALL=no;
  + add 85-altlinux-boot.install plugin that preserves the traditional /boot layout;
  + fall back to kernel-boot-files when kernel-install is unavailable or disabled.
- Ship kernel-install defaults for /boot and a control-selectable BLS profile.
- Allow selecting make-initrd or dracut for BLS with control.
- Support kernels with the image in /lib/modules/<version>/vmlinuz.
- No longer require System.map: run depmod without it.
- Move the /boot layout code from installkernel to the kernel-boot-files helper.
- Skip the /boot symlinks on filesystems that cannot hold them.
- Add README.md.

* Wed Sep 16 2026 Egor Ignatov <egori@altlinux.org> 0.5.6-alt1
- Remove the obsolete lilo and grub helpers, detectloader scripts and rebootin:
  + drop the perl dependency;
  + installkernel: accept and ignore -n, --nolaunch and --label.
- installkernel:
  + report failures in the exit status;
  + fail if BOOTDIR is not a directory or the kernel image is not found;
  + compare INSTALL_PATH of "make install" with the configured BOOTDIR;
  + rebuild U-Boot images when they are out of date;
  + remove a stale /boot/dtb symlink.
- kernel.filetrigger:
  + warn about failed kernel updates;
  + skip the initrd update without a default kernel.

* Mon Sep 01 2025 Alexey Shabalin <shaba@altlinux.org> 0.5.5-alt1
- installkernel: Add dracut support.
- Update /etc/sysconfig/installkernel.

* Thu May 19 2022 Anton Midyukov <antohami@altlinux.org> 0.5.4-alt1
- installkernel: add detect /boot/devicetree
- installkernel: add bootloading with separate partition /boot with extlinux.conf
  (Closes: 41140)
- installkernel: create relative symlink dtb for /boot/devicetree/$VERSION
- installkernel: unset $DTB_DIR, if not exist $DTB_DIR/$VERSION directory
- installkernel: create symlink /boot/dtb, if exist $DTB_DIR/$VERSION
- installkernel: update extlinux.conf, if it exist and exist $DTB_DIR/$VERSION
- installkernel: add entry to extlinux.conf, if DTB_DIR not exist also

* Wed Jun 16 2021 Alexey Sheplyakov <asheplyakov@altlinux.org> 0.5.3-alt2
- installkernel: support call from Linux' install.sh for real

* Sat Dec 07 2019 Vitaly Chikunov <vt@altlinux.org> 0.5.3-alt1
- installkernel: support call from Linux install.sh on `make install'

* Fri Oct 26 2018 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.5.2-alt3
- installkernel: fixed u-boot config handling, again

* Thu Jul 05 2018 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.5.2-alt2
- installkernel: fixed u-boot config handling

* Thu Jul 05 2018 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.5.2-alt1
- installkernel: add extlinux-like u-boot config handling

* Thu Mar 22 2018 Mikhail Efremov <sem@altlinux.org> 0.5.1-alt1
- kernel.filetrigger: Initialize local variables.
- sysconfig/installkernel: Comment out INITRD_GENERATOR.
- kernel.filetrigger: Use is_kernel_version_handled() for modules.

* Tue Mar 20 2018 Mikhail Efremov <sem@altlinux.org> 0.5.0-alt1
- Update /etc/sysconfig/installkernel.
- kernel.filetrigger: Fix kernel removal when
  INITRD_AUTOUPDATE=default.
- installkernel: Use make-initrd by default.
- kernel.filetrigger: Change INITRD_AUTOUPDATE behavior.
- kernel.filetrigger: Fix initrd generating on ucode update.

* Fri Sep 08 2017 L.A. Kostis <lakostis@altlinux.ru> 0.4.25-alt1
- kernel.trigger: added ucode support (tnx ldv@ for code review).

* Thu May 05 2016 Michael Shigorin <mike@altlinux.org> 0.4.24-alt2
- allow both make-initrd and make-initrd2

* Wed Mar 25 2015 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.4.24-alt1
- support for ANY numeral kernel version added

* Fri Nov 22 2013 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.4.23.1-alt1
- installkernel: use trap for temp files (tnx ldv@).
- UBOOT_INITRD_LOAD_ADDRESS is optional.

* Wed Nov 20 2013 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.4.23-alt1
- installkernel: append dtb to multiplatform kernels.

* Tue Jul 09 2013 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.4.22-alt1
- Add support of uboot.

* Sun Apr 07 2013 Dmitry V. Levin <ldv@altlinux.org> 0.4.21-alt1
- kernel.filetrigger: fixed handling of uninstalled kernels
  (by Roman Savochenko; closes: #28647).

* Wed Mar 13 2013 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.4.20-alt1
- installkernel: stop if initrd creation failed

* Thu Jan 31 2013 Michael Shigorin <mike@altlinux.org> 0.4.19-alt1
- installkernel: don't install memtest* in EFI mode (won't boot)

* Thu Dec 13 2012 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.4.18-alt1
- lilo: fix regression introdused by 0.4.15-alt1

* Thu Dec 06 2012 Dmitry V. Levin <ldv@altlinux.org> 0.4.17-alt1
- kernel.filetrigger: added handling of kernel modules,
  obsoletes %%post_kernel_modules and %%postun_kernel_modules.

* Wed Dec 05 2012 Dmitry V. Levin <ldv@altlinux.org> 0.4.16-alt1
- installkernel: run depmod only when installing a kernel.

* Sun Nov 04 2012 Led <led@altlinux.ru> 0.4.15-alt1
- lilo: don't strip label
- conflicts lilo < 22.7.3-alt7

* Thu Oct 20 2011 Anton Protopopov <aspsk@altlinux.org> 0.4.14-alt1
- installkernel: run depmod before creating initrd

* Wed Jul 27 2011 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.4.13-alt1
- support for 3.x kernels added

* Sun Dec 12 2010 Dmitry V. Levin <ldv@altlinux.org> 0.4.12-alt1
- %%pre: when neither /etc/sysconfig/installkernel nor
  /etc/sysconfig/installkernel.rpmsave exists, assume that
  system was configured to use make-initrd (closes: #24739),
  and issue a warning for mkinitrd users.

* Fri Dec 10 2010 Dmitry V. Levin <ldv@altlinux.org> 0.4.11-alt1
- boot_kernel.filetrigger: cleanup,
  do nothing when either /proc or /sys is not mounted.

* Wed Dec 08 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 0.4.10-alt3
- fix options handling bug in installkernel introduced in 0.4.10-alt1
- implement INITRD_AUTOUPDATE={all,default,none} option for automatic
  ramdisks update on kernel install/removal
- set default INITRD_AUTOUPDATE value to 'none'

* Tue Dec 07 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 0.4.10-alt2
- Fixed /etc/sysconfig/installkernel migration issues (ALT #24709):
  + do not switch from mkinitrd to make-initrd if
    make-initrd was not enabled before the update;
  + inherit locally modified config left after make-initrd update

* Tue Dec 07 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 0.4.10-alt1
- introduce NODEFAULT,NOFLAVOUR and KEEPINITRD options for installkernel
- add make-initrd dependency
- add /etc/sysconfig/installkernel from make-initrd

* Mon Nov 29 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 0.4.9-alt2
- ldv@: minor filetrigger patch

* Thu Nov 25 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 0.4.9-alt1
- implement filetrigger for kernel update

* Mon Nov 08 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 0.4.8-alt4
- rider@: add grub2 support to detectloader.sh

* Thu Sep 30 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 0.4.8-alt3
- Remove redundant vmlinuz-smp,vmlinuz-up,initrd-smp.img,initrd-up.img
  links creation
- raorn@: add EXTLINUX support (ALT #24154)
- zerg@: create /boot/vmlinuz-{kflavour} links (ALT #24145)

* Fri Jun 04 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 0.4.8-alt2
- Remove grub-mkconfig call from installkernel (moved to filetrigger)
- (ALT #23333)

* Wed Feb 24 2010 Alexey Gladkov <legion@altlinux.ru> 0.4.8-alt1
- Add make-initrd support.

* Mon Jan 18 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.4.7-alt1
- grub2 support

* Sat Jan 09 2010 Vladislav Zavjalov <slazav@altlinux.org> 0.4.6-alt1
- lilo:
  - protect quotes in lilo.conf values (closes: #22705);
  - remove spaces from labels
- bootloader_utils.pm: cleanup code of getroot()

* Fri Dec 11 2009 Vladislav Zavjalov <slazav@altlinux.org> 0.4.5-alt1
- detectliloboot.sh: return real boot device when raid-extra-boot
  is set to mbr-only

* Tue Oct 13 2009 Vladislav Zavjalov <slazav@altlinux.org> 0.4.4-alt1
- installkernel: improve error messages (closes: #21914)

* Mon Oct 05 2009 Vladislav Zavjalov <slazav@altlinux.org> 0.4.3-alt1
- add convertdev.sh script to convert UUID=.. or LABEL=.. to device names
  use it in detectliloboot.sh and grub scripts (closes #18127)
- bootloader_utils.pm: mnt2dev(): don't use mtab to convert device names

* Mon Sep 21 2009 Vladislav Zavjalov <slazav@altlinux.org> 0.4.2-alt1
- add --label option to installkernel, lilo and grub scripts

* Wed Sep 16 2009 Vladislav Zavjalov <slazav@altlinux.org> 0.4.1-alt1
- installkernel:
  - change lilo restarting logic (closes #1014, #1015, #20695):
    old behaviour: restart lilo if first bootloader found in
      devices from /proc/partitions is lilo
    new one: restart lilo when lilo bootloader is found in
      device from boot= setting in lilo.conf
  - when detectliloboot.sh fails to find device, there are no
    need to run detectloader.sh (thx Dmitry V. Levin)
      (closes: #21106)
  - suppress unwanted output from cd -
- detectloader: replace by two shell scripts:
    detectliloboot.sh -- to get boot device from lilo.conf
    detectloader.sh -- to get bootloader type on the given device or file
- bootloader_utils.pm:
  - (getroot): recognize UUID and LABEL
      (thx Dmitry V. Levin) (closes: #2194, #18127)
  - remove unused functions (partitions, typeOfMBR) used in
      removed detectloader program
- rebootin
  - remove GRUB support
  - fix working with quoted labels in lilo.conf (closes: #11446).
  - cleanup code, improve error and help messages
  - add long options, add -l option for listing available labels.
  - update manpage
- remove URL and Packager tags (thx Dmitry V. Levin).

* Fri Mar 07 2008 Dmitry V. Levin <ldv@altlinux.org> 0.3.3-alt1
- grub: Fixed memtest removal (Alexey Tourbin).
- installkernel:
  + Do not discard /sbin/lilo stdout (Alexey Tourbin).
  + Do not run detectloader in nolaunch mode.
  + Do not invoke "cp" by absolute pathname.
  + Do not touch files in DURING_INSTALL mode,
    thus reverting the change made in 0.3.1-alt2.
  + Replaced non-portable "realpath" with "readlink -e".
  + Fixed xen kernels install (Aleksey Avdeev, #13672).

* Thu Feb 22 2007 Alexey Tourbin <at@altlinux.ru> 0.3.2-alt1
- fixed accidental Windows(tm) removal from lilo.conf (#6102)
- fixed lilo.conf quoting issues (#10903)

* Mon Feb 12 2007 Alexey Gladkov <legion@altlinux.ru> 0.3.1-alt2
- Update symlinks in /boot if DURING_INSTALL specified.

* Fri Feb 09 2007 Alexey Gladkov <legion@altlinux.ru> 0.3.1-alt1.1.1
- NMU:
    - quote lilo parameters.

* Thu Feb 09 2006 Anton Farygin <rider@altlinux.ru> 0.3.1-alt1.1
- NMU:
    - fstab parser fixes (#3318, #8615)
    - installkernel fixes (#4811, #7386)

* Tue Aug 17 2004 Alexey Tourbin <at@altlinux.ru> 0.3.1-alt1
- fixed skiplist processing (Sergey Vlasov, #4254)
- create backup (.old) copies of lilo.conf and grub/menu.lst (#4395)
- installkernel: run mkinitrd(8) without --ifneeded (should hopefully fix #4234 and #4643)

* Fri Jun 11 2004 Alexey Tourbin <at@altlinux.ru> 0.3-alt1
- added support for LABEL and UUID volumes (via /etc/mtab)
- installkernel: save entry for /boot/vmlinuz before upgrade
- installkernel: added support for memtest86
- grub: fix for separate /boot partition, by Sergey Vlasov (#4234)
- started test suite (test.pl)

* Fri May 07 2004 Alexey Tourbin <at@altlinux.ru> 0.2-alt1
- here goes my first major revision; highlights:
  + common.pm -> bootloader_utils.pm, reworked
  + detectloader(1) reworked
  + helpers for lilo(1) and grub(1) configuration files reworked
  + installkernel reworked, /etc/sysconfig/installkernel disappeared

* Wed Mar 19 2003 Peter Novodvorsky <nidd@altlinux.com> 0.1-alt7
- Updated label shorten algorithm in lilo installer script.

* Mon Dec 09 2002 Dmitry V. Levin <ldv@altlinux.org> 0.1-alt6
- Fixed perl dependencies (#0001679).

* Fri Nov 15 2002 Stanislav Ievlev <inger@altlinux.ru> 0.1-alt5
- rebuild
- more features:
    + skiplist for mhz (#0001015)
    + advanced skiping of cdroms (#0001014)

* Fri Mar 15 2002 Dmitry V. Levin <ldv@alt-linux.org> 0.1-alt4
- Fixed configuration options parsing (imz, #0000507).

* Thu Feb 14 2002 Stanislav Ievlev <inger@altlinux.ru> 0.1-alt3
- added new signature for the GRUB

* Fri Nov 23 2001 Dmitry V. Levin <ldv@alt-linux.org> 0.1-alt2
- Added %%build section, autogenerated buildrequires.

* Wed Nov 14 2001 Dmitry V. Levin <ldv@alt-linux.org> 0.1-alt1
- Imported MDK code (to be rewritten).
