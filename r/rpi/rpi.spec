%global _unpackaged_files_terminate_build 1
%def_with check

Name: rpi
Version: 1.5.0
Release: alt1
Summary: Coding-agent runtime and terminal CLI inspired by Pi
License: MIT
Group: Development/Tools
URL: https://rpi.laofu.online
VCS: https://github.com/bigfish1913/pi-rust

Source: %name-%version.tar
Source1: vendor.tar
Patch: alt-disable-self-update.patch
# https://github.com/bigfish1913/pi-rust/pull/771
Patch1: hex-highlights.patch

ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust

%description
Rust-native, library-first coding-agent runtime and terminal CLI
inspired by Pi, with composable LLM providers, tools, sessions,
and plugin ABI.
Ready-to-install extensions live in the online catalog
https://rpi.bigfisharc.cn/packages.html.

%prep
%setup -a1
%autopatch -p1
%rust_prep

%build
%rust_build -p rpi-cli

%install
%rust_install rpi

%check
%rust_test -p rpi-cli -- --test-threads=1 --skip mini_flags_run_in_the_same_host_and_use_its_capacity

%files
%_bindir/rpi

%changelog
* Thu Dec 24 2026 Alexander Makeenkov <amakeenk@altlinux.org> 1.5.0-alt1
- Updated to version 1.5.0.

* Sun Dec 20 2026 Alexander Makeenkov <amakeenk@altlinux.org> 1.4.0-alt1
- Updated to version 1.4.0.

* Thu Dec 17 2026 Alexander Makeenkov <amakeenk@altlinux.org> 1.3.0-alt1
- Updated to version 1.3.0.

* Tue Dec 08 2026 Alexander Makeenkov <amakeenk@altlinux.org> 1.0.1-alt1
- Updated to version 1.0.1.

* Wed Dec 02 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.36.0-alt1
- Updated to version 0.36.0.

* Fri Nov 27 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.31.0-alt1
- Updated to version 0.31.0.

* Sun Nov 22 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.27.1-alt1
- Updated to version 0.27.1.

* Fri Nov 20 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.26.1-alt1
- Updated to version 0.26.1.

* Thu Nov 19 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.26.0-alt1
- Updated to version 0.26.0.

* Tue Nov 17 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.25.0-alt1
- Updated to version 0.25.0.

* Sun Nov 15 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.24.1-alt1
- Updated to version 0.24.1.

* Mon Nov 09 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.21.2-alt1
- Updated to version 0.21.2.

* Sun Nov 08 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.21.1-alt1
- Updated to version 0.21.1.

* Fri Nov 06 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.21.0-alt1
- Updated to version 0.21.0.

* Thu Nov 05 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.20.0-alt1
- Updated to version 0.20.0.

* Wed Nov 04 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.17.1-alt1
- Updated to version 0.17.1.

* Sun Nov 01 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.16.0-alt1
- Updated to version 0.16.0.

* Wed Oct 28 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.12.0-alt1
- Updated to version 0.12.0.

* Tue Oct 27 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.11.0-alt1
- Initial build for ALT.
