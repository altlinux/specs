Name: katifetch
Version: 13.1
Release: alt1

Summary: Customizable command-line system information tool

License: MIT
Group: Monitoring
Url: https://github.com/ximimoments/katifetch
# Source-url: https://github.com/ximimoments/katifetch/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch

# Resolve the commands used unconditionally on Linux for automatic Requires.
BuildRequires: /usr/bin/lscpu /usr/bin/lspci /bin/ps

# Foreign-platform probes, optional desktops and image backends are not required.
%filter_from_requires \,^\(/bin/bash\|/etc/bashrc\|/usr/bin/env\|bash\|coreutils\|findutils\|gawk\|grep\|pciutils\|procps\|sed\|util-linux\)$,!d

%description
Katifetch is a customizable system information tool written in Bash.
It displays operating system, kernel, hardware and desktop information
alongside ASCII artwork, with configurable output and colors.

%prep
%setup

%install
install -Dm755 katifetch.sh %buildroot%_bindir/%name

%check
/bin/bash -n katifetch.sh

%files
%doc README.md LICENSE
%_bindir/%name

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 13.1-alt1
- initial build for Sisyphus (closes: #59959)

