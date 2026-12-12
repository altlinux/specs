Name: icon-themes-mint-l
Version: 1.8.7
Release: alt1

Summary: Mint-L Icon Theme

License: GPLv3 and CC-BY-SA-4.0
Group: Graphical desktop/MATE
URL: https://github.com/linuxmint/mint-l-icons
VCS: https://github.com/linuxmint/mint-l-icons.git

Source: %name-%version.tar

BuildArch: noarch

AutoReqProv: no

Requires: icon-themes-mint-y

%description
Mint-L icon theme contains the folder icons originate from the Arc icon theme.

%package -n folder-color-switcher-mint-l
Summary: Mint-L style for Folder Color Switcher
Group: Graphical desktop/Other
Requires: %name = %EVR

%description -n folder-color-switcher-mint-l
This package contains the style for Folder Color Switcher.

%prep
%setup

# Remove broken links
find usr/share/icons -xtype l -delete

%build

%install
mkdir -p %buildroot%prefix
cp -a usr/* %buildroot%prefix

%files
%doc debian/copyright README.md
%_datadir/icons/Mint-L*

%files -n folder-color-switcher-mint-l
%_datadir/folder-color-switcher/colors.d/Mint-L.json

%changelog
* Sat Dec 12 2026 Alexander Kovalev <alexvk@altlinux.org> 1.8.7-alt1
- New version 1.8.7.

* Mon Nov 23 2026 Alexander Kovalev <alexvk@altlinux.org> 1.8.6-alt2
- Fixed spec.

* Wed Oct 28 2026 Alexander Kovalev <alexvk@altlinux.org> 1.8.6-alt1
- New version 1.8.6.
- Mint-L only provide place icons.
- Inherit and depend on Mint-Y icons for all other icons.

* Sun Oct 04 2026 Alexander Kovalev <alexvk@altlinux.org> 1.8.5-alt1
- New version 1.8.5.

* Sat Sep 26 2026 Alexander Kovalev <alexvk@altlinux.org> 1.8.3-alt1
- New version 1.8.3.

* Tue Jun 02 2026 Alexander Kovalev <alexvk@altlinux.org> 1.8.1-alt1
- New version 1.8.1.

* Sat Jan 17 2026 Alexander Kovalev <alexvk@altlinux.org> 1.8.0-alt1
- New version 1.8.0.

* Wed Sep 03 2025 Alexander Kovalev <alexvk@altlinux.org> 1.7.6-alt1
- New version 1.7.6.

* Sun May 18 2025 Alexander Kovalev <alexvk@altlinux.org> 1.7.4-alt1
- Initial build for ALT.
