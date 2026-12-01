Name: hollywood
Version: 1.26
Release: alt1

Summary: Fill your console with Hollywood melodrama technobabble

License: Apache-2.0
Group: Games/Other
Url: https://github.com/dustinkirkland/hollywood

BuildArch: noarch

# Source-url: https://github.com/dustinkirkland/hollywood/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar

Patch: hollywood-session-cleanup.patch

%description
Hollywood splits your terminal into multiple panes of genuine technobabble,
perfect for the background consoles of a Hollywood technothriller.
Its widgets display system information and animated text using tmux.

%prep
%setup
%patch -p1

%install
install -Dm755 bin/hollywood %buildroot%_bindir/hollywood
mkdir -p %buildroot%_libexecdir/hollywood
cp -a lib/hollywood/. %buildroot%_libexecdir/hollywood/
mkdir -p %buildroot%_datadir/hollywood
cp -a share/hollywood/. %buildroot%_datadir/hollywood/
install -Dm644 share/man/man1/hollywood.1 %buildroot%_man1dir/hollywood.1

%check
# Session cleanup must never signal processes by command-line matching.
if grep -E "\<(pkill|pgrep)\>" bin/hollywood lib/hollywood/*; then
    exit 1
fi
bash -n bin/hollywood
for widget in lib/hollywood/*; do
    bash -n "$widget"
done

%files
%doc README.md debian/copyright
%_bindir/hollywood
%_libexecdir/hollywood/
%_datadir/hollywood/
%_man1dir/hollywood.1*

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 1.26-alt1
- initial build for Sisyphus (closes: #47873)

