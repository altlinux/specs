%def_with check

Name: harec
Version: 0.26.3
Release: alt1
Epoch: 1

Summary: Hare language compiler written in C11 for POSIX-compatible systems
License: GPL-3.0-or-later
Group: Development/Other
Url: https://harelang.org/
Vcs: https://git.sr.ht/~sircmpwn/harec

Source: %name-%version.tar

BuildRequires: qbe >= 1.2

ExclusiveArch: x86_64 aarch64

%description
Harec includes a minimal runtime under rt which is suitable for running
the test suite, but not recommended for production use. See
docs/runtime.txt for details on how to provide your own runtime
implementation, or use the Hare standard library.

%prep
%setup
sed -i "s/\$(ARCH)/%_arch/g" makefiles/linux.mk

%build
cp configs/linux.mk config.mk
%make ARCH=%_arch DEFAULT_TARGET=%_arch

%install
%make PREFIX=%buildroot%_prefix install

%check
%make ARCH=%_arch DEFAULT_TARGET=%_arch check

%files
%_bindir/%name

%changelog
* Wed Dec 16 2026 Ulysses Apokin <ulysses@altlinux.org> 1:0.26.3-alt1
- New version.

* Wed Feb 18 2026 Ulysses Apokin <ulysses@altlinux.org> 1:0.26.0-alt1
- New version.

* Mon Jan 26 2026 Ulysses Apokin <ulysses@altlinux.org> 1:0.25.2-alt1
- New version.

* Thu Jan 30 2025 Ulysses Apokin <ulysses@altlinux.org> 1:0.24.2-alt1
- New version.

* Thu May 19 2022 Fr. Br. George <george@altlinux.org> 2022.05.17-alt1
- Initial build for ALT
