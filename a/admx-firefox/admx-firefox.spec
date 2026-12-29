%define _destdir %_datadir/PolicyDefinitions
%define _unpackaged_files_terminate_build 1

Name: admx-firefox
Version: 8.5
Release: alt1

Summary: Firefox-specific ADMX policy templates
License: MPL-2.0
Group: System/Configuration/Other
Url: https://github.com/mozilla/policy-templates
BuildArch: noarch

BuildRequires: admx-lint

Source0: policy-templates-%version.tar

%description
Firefox-specific ADMX files, which are registry-based policy settings provide
an XML-based structure for defining the display of the Administrative Template
policy settings in the Group Policy Object Editor.

%prep
%setup -q -n policy-templates-%version

%install
mkdir -p %buildroot%_datadir
cp -a windows/ %buildroot%_destdir
for file in %buildroot%_destdir/*.admx %buildroot%_destdir/*-*/*.adml; do
    grep -q "^\(<policyDefinitions\|<policyDefinitionResources\) .*xmlns:xsd=" "$file" ||
        sed -i 's/^\(<policyDefinitions\|<policyDefinitionResources\)/\1 xmlns:xsd="http:\/\/www.w3.org\/2001\/XMLSchema"/' "$file"
    grep -q "^\(<policyDefinitions\|<policyDefinitionResources\) .*xmlns:xsi=" "$file" ||
        sed -i 's/^\(<policyDefinitions\|<policyDefinitionResources\)/\1 xmlns:xsi="http:\/\/www.w3.org\/2001\/XMLSchema-instance"/' "$file"
    grep -q "^\(<policyDefinitions\|<policyDefinitionResources\) .*xmlns=" "$file" ||
        sed -i 's/^\(<policyDefinitions\|<policyDefinitionResources\)/\1 xmlns="http:\/\/schemas.microsoft.com\/GroupPolicy\/2006\/07\/PolicyDefinitions"/' "$file"
done

%check
for file in %buildroot%_destdir/*.admx %buildroot%_destdir/*-*/*.adml; do
    admx-lint --input_file "$file"
done

%files
%doc docs/index.md linux/policies.json
%dir %_destdir
%dir %_destdir/*-*/
%_destdir/*.admx
%_destdir/*/*.adml

%changelog
* Tue Dec 15 2026 Valentin Sokolov <sova@altlinux.org> 8.5-alt1
- Updated Policy templates for Firefox 162 and Firefox ESR 153.9
- Improved Russian descriptions of AIControls policies.

* Mon Nov 09 2026 Valentin Sokolov <sova@altlinux.org> 8.4-alt1
- Update Policy templates for Firefox 158 and Firefox ESR 153.5

* Thu Sep 17 2026 Valentin Sokolov <sova@altlinux.org> 8.3-alt1
- Update Policy templates for Firefox 156 and Firefox ESR 153.3

* Mon Sep 14 2026 Valentin Sokolov <sova@altlinux.org> 8.2-alt1
- Update Policy templates for Firefox 155 and Firefox ESR 153.2.0
- Use versioned source tarball name

* Fri Jul 24 2026 Valentin Sokolov <sova@altlinux.org> 8.0-alt1
- Update Policy templates for Firefox 153 and Firefox ESR 153

* Fri Jul 17 2026 Valentin Sokolov <sova@altlinux.org> 7.12-alt1
- Update Policy templates for Firefox 152 and Firefox ESR 140.12

* Tue May 05 2026 Valentin Sokolov <sova@altlinux.org> 7.10-alt1
- Update Policy templates for Firefox 150 and Firefox ESR 140.10

* Mon Apr 13 2026 Valentin Sokolov <sova@altlinux.org> 7.9.1-alt1
- Update Policy templates for Firefox 149.0.2

* Fri Mar 27 2026 Valentin Sokolov <sova@altlinux.org> 7.9-alt1
- Update Policy templates for Firefox 149 and Firefox ESR 140.9

* Mon Mar 02 2026 Valentin Sokolov <sova@altlinux.org> 7.8-alt1
- Update Policy templates for Firefox 148 and Firefox ESR 140.8

* Thu Jan 29 2026 Valentin Sokolov <sova@altlinux.org> 7.7-alt1
- Update Policy templates for Firefox 147 and Firefox ESR 140.7

* Mon Dec 22 2025 Valentin Sokolov <sova@altlinux.org> 7.6-alt1
- Update Policy templates for Firefox 146 and Firefox ESR 140.6
- Fix bugs (closes: 49103)

* Fri Oct 10 2025 Valentin Sokolov <sova@altlinux.org> 7.3-alt1
- Update Policy templates for Firefox 143 and Firefox ESR 140.3

* Tue Jul 22 2025 Valentin Sokolov <sova@altlinux.org> 7.0-alt1
- Update Policy templates for Firefox 140

* Mon May 26 2025 Valentin Sokolov <sova@altlinux.org> 6.11-alt1
- Update Policy templates for Firefox 139 and Firefox ESR 128.11

* Tue Apr 29 2025 Valentin Sokolov <sova@altlinux.org> 6.10-alt1
- Update Policy templates for Firefox 138 and Firefox ESR 128.10
- Fixed links and added supported versions(closes: 49087, 49089)

* Mon Mar 31 2025 Valentin Sokolov <sova@altlinux.org> 6.8-alt1
- Update Policy templates for Firefox 136 and Firefox ESR 128.8

* Wed Nov 27 2024 Valentin Sokolov <sova@altlinux.org> 6.5-alt1
- Update Policy templates for Firefox 133 and Firefox ESR 128.4

* Mon Nov 25 2024 Valentin Sokolov <sova@altlinux.org> 6.4-alt1
- Update Policy templates for Firefox 132 and Firefox ESR 128.4
- Update descriptions in Russian-language group policy templates

* Fri Oct 11 2024 Valentin Sokolov <sova@altlinux.org> 6.3-alt1
- Update Policy templates for Firefox 128 and Firefox ESR 128
- Added support for Russian-language group policy templates

* Tue Aug 06 2024 Valentin Sokolov <sova@altlinux.org> 6.0-alt1
- Update Policy templates for Firefox 128 and Firefox ESR 128

* Mon Jul 08 2024 Valentin Sokolov <sova@altlinux.org> 5.12-alt1
- Update Policy templates for Firefox 127 and Firefox ESR 115.12

* Fri May 10 2024 Evgeny Sinelnikov <sin@altlinux.org> 5.10-alt1
- Update Policy templates for Firefox 125 and Firefox ESR 115.10

* Tue Mar 05 2024 Valentin Sokolov <sova@altlinux.org> 5.8-alt1
- Update Policy templates for Firefox 123 and Firefox ESR 115.8

* Fri Feb 09 2024 Valentin Sokolov <sova@altlinux.org> 5.7-alt1
- Update Policy templates for Firefox 122 and Firefox ESR 115.7

* Thu Jan 11 2024 Valentin Sokolov <sova@altlinux.org> 5.6-alt1
- Update Policy templates for Firefox 121 and Firefox ESR 115.6

* Thu Nov 23 2023 Evgeny Sinelnikov <sin@altlinux.org> 5.5-alt1
- Update Policy templates for Firefox 120 and Firefox ESR 115.5
- Add "Enable or disable printing" policy support

* Fri Oct 20 2023 Evgeny Sinelnikov <sin@altlinux.org> 5.3-alt1
- Update Policy templates for Firefox 118 and Firefox ESR 115.3

* Fri Oct 20 2023 Evgeny Sinelnikov <sin@altlinux.org> 4.12-alt1
- Update Policy templates for Firefox 114 and Firefox ESR 102.12

* Tue Oct 25 2022 Evgeny Sinelnikov <sin@altlinux.org> 4.4-alt1
- Update Policy templates for Firefox 106 and Firefox ESR 102.4
- This release contains some typo fixes and new Russian translations
  thanks to lepata@

* Wed Sep 14 2022 Evgeny Sinelnikov <sin@altlinux.org> 4.1-alt1
- Update Policy templates for Firefox 103 and Firefox ESR 102.1
- While these templates will work for Firefox ESR 91, they contain
  new policies that are not in Firefox ESR 91:
  + ExemptDomainFileTypePairsFromFileTypeDownloadWarnings
  + StartDownloadsInTempDirectory
  + UseSystemPrintDialog

* Mon Sep 06 2021 Alenka Glukhovskaya <alenka@altlinux.org> 3.0-alt1
- Update to new release

* Sun Jul 18 2021 Evgeny Sinelnikov <sin@altlinux.org> 2.12-alt1
- Update to new release
- Add admx-lint check with special workaround:
  https://github.com/altlinux/admx-lint/issues/1

* Fri May 07 2021 Evgeny Sinelnikov <sin@altlinux.org> 2.10-alt1
- Update to new release with russian translation
- Set right URL of upstream project

* Fri Apr 02 2021 Alenka Glukhovskaya <alenka@altlinux.org> 2.9-alt1
- Initial release 

