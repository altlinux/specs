%define _unpackaged_files_terminate_build 1

Name: fex-emu-rootfs-alt
Version: 20261224
Release: alt1

Summary: ALT Linux based RootFS for the FEX emulator
License: 0BSD and AFL-2.1 GPL-2.0-or-later and ALT-Cyrus and ALT-Public-Domain and Apache-2.0 and Apache-2.0 OR GPL-2.0-or-later OR LGPL-2.1-or-later and Apache-2.0 with LLVM-exception and Apache License v2 and Artistic and Artistic-1.0 OR GPL-2.0-or-later and ASL 2.0 and ASLv2.0 and BSD and BSD-2-Clause and BSD-2-Clause or LGPL-2.1 and BSD-2-Clause-Patent and GPL-2.0-only and BSD-3-Clause and BSD-3-Clause AND Apache-2.0 AND ISC and BSD-3-Clause and GPL-2.0-or-later and BSD-3-Clause AND LGPL-2.1-or-later AND GPL-2.0-or-later and BSD-3-Clause and MIT and ISC and ALT-Public-Domain and BSD-3-Clause or GPL-2.0-only and BSD-3-Clause or GPLv2+ and BSD or GPL and BSD-style and bzip2-1.0.6 and CC0-1.0 and CC-BY-SA-3.0 and LGPL-3.0 and curl and Distributable and Distributable (see COPYING file) and Freely distributable and FTL or GPLv2+ and GPL and GPL-2.0 and GPL-2.0 and GPL-2.0-or-later and LGPL-2.1-or-later and BSD-3-Clause and BSD-4-Clause-UC and ALT-Public-Domain and GPL-2.0-only and GPL-2.0-only and LGPL-2.1 and GPL-2.0-only or BSD-3-Clause and GPL-2.0-only with Linux-syscall-note and GPL-2.0-or-later and GPL-2.0-or-later and GFDL-1.3-or-later and GPL-2.0-or-later and LGPL-2.0-or-later and MIT and GPL-2.0-or-later AND LGPL-2.1-or-later and GPL-2.0-or-later AND LGPL-2.1-or-later AND GPL-3.0-or-later and GPL-2.0-or-later or BSD-3-Clause and GPL-2.0-or-later or LGPL-3.0-or-later and GPL-3.0-or-later and GPL or LGPL and GPL or Artistic and GPLv2 and GPLv2+ and GPLv2+ AND LGPL-2.1+ and GPLv2 and LGPLv2+ and GPLv2+ and LGPLv2+ and GPLv2+ and LGPLv2+ and CC-BY-SA and CC-BY and GPLv2+ and LGPLv2+ with exceptions and GPLv2+ or BSD and GPLv2+ or BSD 3-clause and GPLv2+ or LGPLv2.1+ and GPLv2+ or LGPLv3+ and GPLV2+ or LGPLv3+ and (GPLv2+ or LGPLv3+) and GPLv3+ and GPLv3 and GPLv3+ and GPLv3+ and (GPLv2+ or LGPLv3+) and GPLv3+ and LGPLv2.1+ and GFDL-1.2+ and GPLv3 and LGPLv3 and GPLv3+ and LGPLv3+ and GPLv3 or BSD and ICU and BSD-3-Clause and Unicode-TOU and naist-2003 and LGPL and LGPL-2.0 and LGPL-2.0-or-later and LGPL-2.0-or-later and MPL-1.1 and LGPL-2.0-or-later and UCD and LGPL-2.1 and LGPL-2.1+ and LGPL-2.1 and GPL-2.0 and LGPL-2.1+ and ISC and BSD-3-Clause and GPL-2.0-or-later and LGPL-2.1-only and LGPL-2.1-only and GPL-2.0-only and (LGPL-2.1-only OR MPL-1.1) AND BSD-2-Clause AND LGPL-2.1-only and LGPL-2.1-or-later and LGPL-2.1-or-later and LGPL-3.0-or-later and GPL-2.0-or-later and GPL-3.0-or-later and GPL-3.0-or-later with GCC-exception-3.1 and LGPL-2.1-or-later or MPL-1.0 and LGPL-3.0-or-later and LGPL-3.0-or-later and GFDL-1.3-or-later and LGPL-3.0-or-later AND LGPL-2.0-or-later AND BSD-3-Clause-Open-MPI and LGPLv2 and LGPLv2+ and LGPL v2.1 and LGPLv2.1 and LGPLv2.1+ and LGPLv2+ and GPLv3+ and GPLv2+ and Verbatim and Public Domain and LGPLv2+ or MPLv1.1 and LGPLv3+ and libtiff and MIT and MIT and GPL-2.0 and MIT or GPL-3.0 and MIT X11 and MIT or X11 and MPL-2.0 and None and Nvidia Free and OLDAP-2.8 and OpenSSL and Permissive and PNGv2 and public domain and Public Domain and Python and Sleepycat and TU-Berlin-2.0 and Vim and WTFPL and X11 and X11 or MIT and Zlib and Zlib and MIT
Group: Emulators

Url: https://fex-emu.com
Vcs: https://github.com/FEX-Emu/FEX

ExclusiveArch: aarch64

Source0: default.erofs
Source1: Config.json
Source2: packages-%version.txt

Requires: fex-emu
Requires: fuse-erofs

%description
ALT Linux based RootFS image for the FEX emulator: the x86 and x86-64 guest
userland (glibc, graphics, audio, networking) used to run dynamically linked
x86 binaries on AArch64 hosts.

The package installs the prebuilt image into %_datadir/fex-emu/RootFS and
sets the global FEX default (RootFS=default), so FEX works out of the box;
a user-level FEX configuration still takes precedence.

The image's Vulkan stack includes Mesa drivers for ARM host GPUs (panvk,
asahi, v3dv, turnip) privately rebuilt for x86 and x86-64 so the guest can
drive the host GPU through the forwarded DRM render node (see
mesa-arm-vulkan.spec.patch in the source repository). Validated on
Mali-G610 (RK3588); the other GPU families are build-tested only.

The image is built from a Sisyphus snapshot (see packages-%version.txt for
the exact package list it was built against).

%install
install -Dpm0644 %SOURCE0 %buildroot%_datadir/fex-emu/RootFS/default.erofs
install -Dpm0644 %SOURCE1 %buildroot%_datadir/fex-emu/Config.json
install -Dpm0644 %SOURCE2 %buildroot%_docdir/%name-%version/packages.txt

%files
%_docdir/%name-%version
%_datadir/fex-emu/Config.json
%_datadir/fex-emu/RootFS/default.erofs

%changelog
* Thu Dec 24 2026 Nazarov Denis <nenderus@altlinux.org> 20261224-alt1
- Fresh Sisyphus snapshot (20261224).
- Guest hardware Vulkan: Mesa rebuilt privately for x86_64 and i586 with
  the ARM GPU Vulkan drivers enabled - panvk (Mali), asahi (Apple),
  v3dv (Broadcom/RPi), turnip (Adreno); see mesa-arm-vulkan.spec.patch,
  the ICDs are packaged into xorg-dri-swrast. Guest apps drive the host
  GPU through the forwarded DRM render node, same mechanism as the
  already working Panfrost GL; validated on Mali-G610 (RK3588), the
  other GPU families are build-tested only.

* Wed Dec 16 2026 Nazarov Denis <nenderus@altlinux.org> 20261216-alt2
- Fix global config: a named RootFS must be referenced by its full filename
  (default.erofs) - FEX does not append the extension.

* Wed Dec 16 2026 Nazarov Denis <nenderus@altlinux.org> 20261216-alt1
- Initial build for ALT Linux.
