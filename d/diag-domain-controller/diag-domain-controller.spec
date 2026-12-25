%define _unpackaged_files_terminate_build 1
%define diagnostic_tool domain-controller

Name: diag-%diagnostic_tool
Version: 0.6.0
Release: alt1

Summary: Domain Controller Diagnostic Tool
License: GPLv3
Group: System/Configuration/Other
URL: https://altlinux.space/alterator/diag-domain-controller
BuildArch: noarch
Source: %name-%version.tar

Requires: alterator-module-executor >= 0.1.29
Requires: alterator-interface-diag = 0.1.5
Requires: jq
Requires: netcat

BuildRequires(pre): rpm-macros-alterator
%ifnarch %e2k
BuildRequires: shellcheck
%endif
BuildRequires: alterator-entry bats
BuildRequires: samba
BuildRequires: /dev
BuildRequires: /proc

%filter_from_requires /\/bin\/samba-tool/d

%description
Domain Controller Diagnostic Tool.

%prep
%setup

%build
%make_build

%install
%makeinstall

%check
%ifnarch %e2k
shellcheck %name
%endif
%make check

%files
%_bindir/%name
%_man1dir/%name.*
%_alterator_datadir/backends/%name.backend
%_alterator_datadir/diagnostictools/%diagnostic_tool.diag
%_iconsdir/hicolor/scalable/apps/%name.svg

%changelog
* Thu Dec 24 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.6.0-alt1
- Deleted func are_there_errors_in_samba_databases, edited
  description and man-file (thx Movchan Anton)
- Validate Kerberos ticket lifetime parameters in smb.conf,
  GptTmpl.inf and gpo.tdb: - check parameter presence, integer type,
  sign and ranges;  - check valid special values from invalid negative
  values; - handle -1 and 0 according; - detect unsafe cached values
  such as -24 and 0; - verify converted GPO values against gpo.tdb; -
  detect missing and stale values left in gpo.tdb; - report differences
  between effective GPO and smb.conf values (thx Movchan Anton)
- Added test is_dns_backend_correct. The DNS server currently
  in use is identified and compared against the one specified in
  smb.conf. Added test description and changed man-file (thx Movchan Anton)
- Added join_domain_controller_ports_listening test (thx Movchan Anton)
- Added description for new listening ports test on a join domain,
  changed man-file, added description for ipAddressDC (thx Movchan Anton)
- Changed TMP environment variable (thx Movchan Anton)
- Added Samba replication status test - is_status_replication_ok. For
  autorisation used data from DC (thx Movchan Anton)
- Added description for Samba replication status test (thx Movchan Anton)
- Changed man-file for Samba replication status test (thx Movchan Anton)
- Added service status check. Removed dependency on the order of
  fields in systemctl show (thx Movchan Anton)
- Changed etc to configs directory in created report-archive (thx Movchan Anton)
- Added tests for created archive. Included - Created and unpacking
  tar.gz, checking including journal report and manifest, checking
  incliding all accessible conf-file, checking absence of a secret
  file krb5.keytab (thx Movchan Anton)
- Collect Samba, Kerberos, DNS, hostname and Chrony
  configuration. Include *.conf fragments from krb5.conf.d and
  chrony.d. Skip missing files and record their status in the
  report. Preserve original paths and restrict archive permissions
  to 0600 (thx Movchan Anton)
- Changed manual. Added information about the configuration files,
  which will be added to the createdreport-archive. (thx Movchan Anton)
- fix: fix: added separation of the test and its result for graphics (thx Sergey Savelev)
- fix: correct handling of samba-tool in is_list_trusts_validated (thx Sergey Savelev)
- fix: adjusted port handling for chrony (thx Sergey Savelev)
- refactor: removed unnecessary logic with Kerberos ticket expiration
  checks (thx Sergey Savelev)
- ci: add sast for shell scripts (thx shshnik)
- feat: added tests to verify the validity of the Kerberos tickets
  lifetime (thx Sergey Savelev)
  
* Wed Mar 11 2026 Kozyrev Yuri <kozyrevid@altlinux.org> 0.5.0-alt1
- feat: added smb and nmb service checks
- refactor: replaced service_running with service_status
- feat: split into tool on two buses
- build: moved to make build
- chore: added auto test
- chore: added man
- ci: add check current tag with Sisyphus (thx Maria Alexeeva)

* Wed Mar 04 2026 Kozyrev Yuri <kozyrevid@altlinux.org> 0.4.5-alt2
- updated interface dependancy

* Mon Feb 09 2026 Andrey Limachko <liannnix@altlinux.org> 0.4.5-alt1
- fix: update diag name and display names

* Wed Dec 17 2025 Kozyrev Yuri <kozyrevid@altlinux.org> 0.4.4-alt1
- build: updated vertion in script
- fix: fixed warnings on disabled samba in prediag
- feat: added reverse_with_warnings prediag mode

* Fri Dec 12 2025 Kozyrev Yuri <kozyrevid@altlinux.org> 0.4.3-alt1
- build: removed /bin/samba-tool dependancy
- fix: fixed false negative results on warnings

* Wed Dec 10 2025 Andrey Limachko <liannnix@altlinux.org> 0.4.2-alt1
- fix: removed samba db check from prediag (thx Kozyrev Yuri)
- fix: added env var to list metod (thx Kozyrev Yuri)
- fix: added env var status check (thx Kozyrev Yuri)
- fix: fixed deploy mode var name (thx Kozyrev Yuri)
- feat: excluded some stuff from prediag (thx Kozyrev Yuri)
- feat: added different prediag actions (thx Kozyrev Yuri)
- feat: started using deploy_mode handler (thx Kozyrev Yuri)
- feat: added implementation of deploy_mode env var handling (thx Kozyrev Yuri)
- feat: added deploy_mode env var in alterator files (thx Kozyrev Yuri)
- fix: fixed the logic of the __package_installed function (thx Sergey Savelev)

* Fri Nov 28 2025 Kirill Sharov <sheriffkorov@altlinux.org> 0.4.1-alt1
- NMU: added 'exit_status = true' for new version of executor

* Sat May 31 2025 Andrey Limachko <liannnix@altlinux.org> 0.4-alt1
- added the is_nslcd_service_disabled test (thx Sergey Savelev)
- added the is_nscd_service_disabled test (thx Sergey Savelev)
- added the is_list_trusts_validated test (thx Sergey Savelev)
- added the is_dns_lookup_realm_disabled test (thx Sergey Savelev)

* Wed May 07 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.3-alt1
- fix: the fixed the is_sections_with_domain_name_in_krb5_empty test (thx Sergey Savelev)
- fix: fixed the does_sysvol_contain_necessary_files test (thx Sergey Savelev)
- For a test to verify that the [realms] and [domain_realm] sections
  from krb5.conf are empty, the corresponding section has been added
  to the .diag file (thx Sergey Savelev)
- Added check that [realms] and [domain_realm] sections are not empty (thx Sergey Savelev)
- The logic of the function for checking the caching of Kerberos
  tickets has been changed (thx Sergey Savelev)
- The function for checking the entry "nameserver 127.0.0.1" in
  the configuration file resolv.conf has been updated (thx Sergey Savelev)
- The logic of tests based on timedatectl has become simpler (thx Sergey Savelev)
- Changed the function to check if the samba service is running (thx Sergey Savelev)
- Added side function to check if service is active (thx Sergey Savelev)
- Fixed output of errors related to samba-tool (thx Sergey Savelev)
- To check the location of the folder with the domain name in sysvol
  in the file .diag has added a corresponding section (thx Sergey Savelev)
- Added a test to check for non-empty "Policies" and "scripts"
  folders in sysvol/<domain_name> (thx Sergey Savelev)
- The function for checking the domain name match from smb.conf
  and krb5.conf uses functions to get domain names from these files (thx Sergey Savelev)
- The function to check for the required domain name in resolv.conf
  uses the function to get the domain name from krb5.conf and the
  list of domain names from resolv.conf (thx Sergey Savelev)
- In the hostname validation test, a function is called to get the
  domain name from smb.conf (thx Sergey Savelev)
- Variables containing the domain name from different configuration
  files are rendered as separate functions (thx Sergey Savelev)
- Add port listening test to .diag (thx Sergey Savelev)
- Added a test to verify that certain ports are being listened to
  by the necessary services (thx Sergey Savelev)
- The function to verify that the "samba" package is installed
  in the system is simplified, a side function is used to check the
  installed packages (thx Sergey Savelev)
- Added a side function to check that packages are installed in
  the system (thx Sergey Savelev)

* Fri Feb 21 2025 Andrey Limachko <liannnix@altlinux.org> 0.2.1-alt1
- Fixed typo in is_ntp_service_running test

* Fri Jan 24 2025 Andrey Limachko <liannnix@altlinux.org> 0.2-alt1
- Add -a|--alterator option to output test results in
  alteratorctl/Adt
- Shellcheck refactoring

* Thu Dec 12 2024 Andrey Limachko <liannnix@altlinux.org> 0.1-alt1
- The structure of the files .diag and .backend has been rewritten
  to the toml format (thx Sergey Savelev)

* Fri Dec 06 2024 Evgenii Sozonov <arzdez@altlinux.org> 0.0.3-alt1
- The multiple systemctl call has been removed, and the
  is_domain_info_available function has been adjusted (thx Sergey Savelev)
- Added FQDN validation, removed multiple calls to samba-tool
  and systemctl (thx Sergey Savelev)
- Fixed a typo in the is_hostname_static_and_transient test (thx Sergey Savelev)
- Added a check for the existence of the timedatectl command in
  is_ntp_service_running (thx Sergey Savelev)
- Added a check for the existence of the timedatectl command in
  is_time_synchronization_enabled (thx Sergey Savelev)
- Fixed a typo in the is_domain_info_available test comment (thx Sergey Savelev)
- The output of archive creation information has been fixed and
  the archiving method has been changed from zip to tar (thx Sergey Savelev)
- Added a line to notify the user about using testparm in the test
  does_smb_realm_and_krb5_default_realm_it_match (thx Sergey Savelev)
- Added output of files from the sysvol directory in the
  is_not_empty_sysvol test (thx Sergey Savelev)
- Modify test correct hostname (thx Sergey Savelev)

* Thu Oct 10 2024 Dmitriy Voropaev <voropaevdmtr@altlinux.org> 0.0.2-alt1
  Author: Sergey Savelev <savelevsa@basealt.ru>
- The version has been changed.
- Added a test to check the permanent and temporary hostname.
- Added a test to check for the presence of the krb5.conf file.
- Added a test to check for the presence of the smb.conf file.
- Added a test to check the method of caching Kerberos tickets.
- Added a verification test: for whether the search for the kerberos domain name
  via DNS is enabled.
- Added a test to check for the presence of the resolv.conf file.
- Added a test to check the match of the realm record from the krb5.conf file
  and the domain name from the resolv.conf file.
- Added a test to check the match of the realm record from the smb.conf file and
  from the krb5.conf file.
- Added the implementation of saving the report in the terminal and in ADT.

* Thu Aug 22 2024 Evgeny Sinelnikov <sin@altlinux.org> 0.0.1-alt2
- initial first build for Sisyphus

* Thu Aug 08 2024 Sergey Savelev <savelevsa@basealt.ru> 0.0.1-alt1
- initial build

