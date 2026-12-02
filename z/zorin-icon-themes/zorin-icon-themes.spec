# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

Name: zorin-icon-themes
Version: 4.0.9
Release: alt1
Summary: Zorin icon themes

License: CC-BY-SA-4.0
Group: Graphical desktop/GNOME
URL: https://github.com/ZorinOS/zorin-icon-themes

Source: %name-%version.tar

BuildArch: noarch
AutoReqProv: no

%description
The Zorin icon theme provided in a variety of color combinations.

%define themes Zorin ZorinBlue-Dark ZorinBlue-Light ZorinGreen-Dark ZorinGreen-Light ZorinGrey-Dark ZorinGrey-Light ZorinOrange-Dark ZorinOrange-Light ZorinPurple-Dark ZorinPurple-Light ZorinRed-Dark ZorinRed-Light ZorinBrown-Dark ZorinBrown-Light ZorinYellow-Dark ZorinYellow-Light

%{expand:%(\
    for theme in %{themes}; do \
        echo -e "%%package -n icon-theme-$theme";\
        echo -e "Summary: $theme icon theme\nGroup: Graphical desktop/GNOME\n";\
        echo -e "%%description -n icon-theme-$theme\n$theme icon theme.\n";\
        echo -e "%%files -n icon-theme-$theme\n%%_iconsdir/$theme/\n";\
    done\
)}

%prep
%setup
# Remove bad symlinks
find . -name mintwelcome.png -delete

%install
mkdir -p %buildroot%_iconsdir
cp -a Zorin* %buildroot%_iconsdir
#Remove 512x512@2x directories to prevent OOM in gtk4-update-icon-cache
rm -r %buildroot%_iconsdir/*/512x512@2x

%changelog
* Mon Nov 30 2026 Kirill Izmestev <felixz@altlinux.org> 4.0.9-alt1
- New version 4.0.9.
- Remove 512@2x directories to prevent OOM
  in gtk4-update-icon-cache (ALT #44076).

* Thu Jun 25 2026 Kirill Izmestev <felixz@altlinux.org> 4.0.8-alt1
- New version 4.0.8.

* Sun Apr 05 2026 Kirill Izmestev <felixz@altlinux.org> 4.0.7-alt1
- New version 4.0.7.

* Wed Mar 25 2026 Kirill Izmestev <felixz@altlinux.org> 4.0.6-alt2
- Add abort the build if unpacked files.
- Packed new themes: ZorinBrown-Dark, ZorinBrown-Light, ZorinYellow-Dark,
  ZorinYellow-Light.

* Mon Oct 13 2025 Andrey Cherepanov <cas@altlinux.org> 4.0.6-alt1
- New version.

* Thu Sep 11 2025 Andrey Cherepanov <cas@altlinux.org> 4.0.5-alt1
- New version.

* Fri Aug 22 2025 Andrey Cherepanov <cas@altlinux.org> 4.0.4-alt1
- New version.

* Tue Aug 19 2025 Andrey Cherepanov <cas@altlinux.org> 4.0.3-alt1
- New version.

* Sat Jul 26 2025 Andrey Cherepanov <cas@altlinux.org> 4.0.2-alt1
- New version.

* Tue Jul 01 2025 Andrey Cherepanov <cas@altlinux.org> 4.0-alt1
- New version.

* Wed Jun 25 2025 Andrey Cherepanov <cas@altlinux.org> 3.4.1-alt1
- New version.

* Sat Jun 21 2025 Andrey Cherepanov <cas@altlinux.org> 3.4-alt1
- New version.

* Sun Mar 09 2025 Kirill Izmestev <felixz@altlinux.org> 3.3.2-alt1
- new version 3.3.2

* Wed Sep 18 2024 Kirill Izmestev <felixz@altlinux.org> 3.3.1-alt1
- new version 3.3.1

* Fri May 24 2024 Kirill Izmestev <felixz@altlinux.org> 3.3-alt1
- new version 3.3

* Thu Dec 14 2023 Kirill Izmestev <felixz@altlinux.org> 3.2-alt1
- new version 3.2

* Sat Nov 25 2023 Kirill Izmestev <felixz@altlinux.org> 3.1.1-alt1
- new version 3.1.1

* Thu Nov 23 2023 Kirill Izmestev <felixz@altlinux.org> 3.1-alt1
- new version 3.1

* Sat Nov 18 2023 Kirill Izmestev <felixz@altlinux.org> 3.0.4-alt1
- new version 3.0.4

* Wed Nov 15 2023 Kirill Izmestev <felixz@altlinux.org> 3.0.3-alt1
- new version 3.0.3

* Sat Nov 11 2023 Kirill Izmestev <felixz@altlinux.org> 3.0.2-alt1
- new version 3.0.2

* Tue Nov 07 2023 Kirill Izmestev <felixz@altlinux.org> 3.0.1-alt1
- new version 3.0.1

* Mon Nov 06 2023 Kirill Izmestev <felixz@altlinux.org> 3.0-alt1
- New version.

* Sat Oct 28 2023 Kirill Izmestev <felixz@altlinux.org> 2.9.15-alt1
- New version.

* Tue Oct 24 2023 Kirill Izmestev <felixz@altlinux.org> 2.9.14-alt1
- New version.

* Mon Feb 13 2023 Kirill Izmestev <felixz@altlinux.org> 2.9.12-alt1
- New version.

* Thu Jan 12 2023 Kirill Izmestev <felixz@altlinux.org> 2.9.11-alt1
- New version.

* Tue Sep 06 2022 Andrey Cherepanov <cas@altlinux.org> 2.9.10-alt1
- New version.

* Wed Aug 10 2022 Andrey Cherepanov <cas@altlinux.org> 2.9.9-alt1
- New version.

* Sun Jul 10 2022 Andrey Cherepanov <cas@altlinux.org> 2.9.8-alt1
- New version.

* Thu Feb 10 2022 Andrey Cherepanov <cas@altlinux.org> 2.9.7-alt1
- New version.

* Tue Jan 25 2022 Andrey Cherepanov <cas@altlinux.org> 2.9.5-alt1
- New version.

* Mon Nov 15 2021 Andrey Cherepanov <cas@altlinux.org> 2.9.4-alt1
- New version.

* Wed Nov 10 2021 Andrey Cherepanov <cas@altlinux.org> 2.9.3-alt1
- New version.

* Fri Nov 05 2021 Andrey Cherepanov <cas@altlinux.org> 2.9.2-alt1
- New version.

* Mon Oct 11 2021 Andrey Cherepanov <cas@altlinux.org> 2.9-alt1
- New version.

* Fri Aug 13 2021 Andrey Cherepanov <cas@altlinux.org> 2.8.11-alt1
- New version.

* Sat Aug 07 2021 Andrey Cherepanov <cas@altlinux.org> 2.8.10-alt1
- New version.

* Wed Jul 28 2021 Andrey Cherepanov <cas@altlinux.org> 2.8.8-alt1
- New version.

* Sat Jul 24 2021 Andrey Cherepanov <cas@altlinux.org> 2.8.7-alt1
- New version.

* Mon Jun 21 2021 Andrey Cherepanov <cas@altlinux.org> 2.8.5-alt1
- New version.

* Sat Jun 19 2021 Andrey Cherepanov <cas@altlinux.org> 2.8.4-alt1
- New version.

* Wed May 05 2021 Andrey Cherepanov <cas@altlinux.org> 2.8.3-alt1
- New version.

* Mon May 03 2021 Andrey Cherepanov <cas@altlinux.org> 2.8.2-alt1
- New version.

* Thu Apr 29 2021 Andrey Cherepanov <cas@altlinux.org> 2.8.1-alt1
- New version.

* Sun Apr 18 2021 Andrey Cherepanov <cas@altlinux.org> 2.7.9-alt1
- New version.

* Mon Apr 13 2020 Andrey Cherepanov <cas@altlinux.org> 2.4.5-alt1
- New version.

* Wed Apr 01 2020 Andrey Cherepanov <cas@altlinux.org> 2.2.10-alt1
- Initial build in Sisyphus.
