Name: grc
Version: 1.13
Release: alt1

Summary: Generic colouriser for log files and command output

License: GPL-2.0-or-later
Group: Text tools
Url: https://github.com/garabik/grc
# Source-url: https://github.com/garabik/grc/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-python3

%description
Generic Colouriser makes log files and command output more readable by
inserting ANSI colour codes. The grcat filter uses regular expressions
from configuration files, and the grc frontend selects a suitable filter
for the command it runs.

%prep
%setup

%install
install -Dpm755 grc %buildroot%_bindir/grc
install -Dpm755 grcat %buildroot%_bindir/grcat
install -d %buildroot%_datadir/grc
install -pm644 colourfiles/conf.* %buildroot%_datadir/grc/
install -Dpm644 grc.conf %buildroot%_sysconfdir/grc.conf
install -Dpm644 grc.fish %buildroot%_sysconfdir/grc.fish
install -Dpm644 grc.zsh %buildroot%_sysconfdir/grc.zsh
install -Dpm644 grc.sh %buildroot%_sysconfdir/profile.d/grc.sh
install -Dpm644 _grc %buildroot%_datadir/zsh/site-functions/_grc
install -Dpm644 grc.1 %buildroot%_man1dir/grc.1
install -Dpm644 grcat.1 %buildroot%_man1dir/grcat.1

%check
python3 - <<'PY'
import re
import subprocess
import sys
sample = b'+added line\n-removed line\n unchanged\n'
result = subprocess.run([sys.executable, 'grcat', 'colourfiles/conf.diff'],
                        input=sample, capture_output=True, check=True)
assert b'\x1b[' in result.stdout, result.stdout
assert re.sub(rb'\x1b\[[0-9;]*m', b'', result.stdout) == sample
PY

%files
%doc README.markdown CREDITS Regexp.txt debian/copyright debian/changelog
%_bindir/grc
%_bindir/grcat
%_datadir/grc/
%_datadir/zsh/site-functions/_grc
%config(noreplace) %_sysconfdir/grc.conf
%config(noreplace) %_sysconfdir/grc.fish
%config(noreplace) %_sysconfdir/grc.zsh
%config(noreplace) %_sysconfdir/profile.d/grc.sh
%_man1dir/grc.1*
%_man1dir/grcat.1*

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 1.13-alt1
- initial build for Sisyphus (closes: #48258)

