%set_python3_req_method strict

Name: msg-newviewer
Version: 2.0
Release: alt1

Summary: Viewer and converter for Microsoft Outlook MSG files

License: LGPL-3.0-or-later
Group: Office
Url: https://github.com/x09/msg-newviewer
# Source-url: https://github.com/x09/msg-newviewer/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-python3
BuildRequires: desktop-file-utils
# Used by the attachment open action.
Requires: /usr/bin/xdg-open

%description
MSG NewViewer displays Microsoft Outlook messages, recipients and attachments
using Python and Tkinter. It also converts MSG files to text or HTML and
extracts attachments from the command line. The MSG parser implements the
open Microsoft specifications without requiring Outlook or extract-msg.

%prep
%setup

%install
install -Dpm755 %name %buildroot%_bindir/%name
install -Dpm644 %name.desktop %buildroot%_desktopdir/%name.desktop
install -Dpm644 application-vnd.ms-outlook.xml \
    %buildroot%_datadir/mime/packages/%name.xml
install -Dpm644 icons/%name.svg \
    %buildroot%_iconsdir/hicolor/scalable/apps/%name.svg
for size in 16 24 32 48 64 128 256 512; do
    install -Dpm644 icons/%name-$size.png \
        %buildroot%_iconsdir/hicolor/${size}x${size}/apps/%name.png
done

%check
desktop-file-validate %buildroot%_desktopdir/%name.desktop
python3 %buildroot%_bindir/%name --help

%files
%doc README.md LICENSE
%_bindir/%name
%_desktopdir/%name.desktop
%_datadir/mime/packages/%name.xml
%_iconsdir/hicolor/*/apps/%name.*

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 2.0-alt1
- initial build for Sisyphus (closes: #59968)

