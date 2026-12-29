%define _unpackaged_files_terminate_build 1
%define service service-samba-ad
%define module_name alterator_service_samba_ad
%define schema_name service_samba_ad.schema.json
Name: alterator-service-samba-ad
Version: 0.8.8
Release: alt2

Summary: Service for Samba AD management
License: GPLv3
Group: System/Configuration/Other
URL: https://altlinux.space/alterator/alterator-service-samba-ad

BuildArch: noarch
Source0: %name-%version.tar
Source1: %pyproject_deps_config_name

BuildRequires(pre): rpm-macros-alterator
BuildRequires(pre): rpm-build-pyproject
BuildRequires: alterator-entry
# PyPI names differ from ALT RPM names; the Python subpackage requires them explicitly.
%add_pyproject_deps_runtime_filter '^dbus-python$' '^python-augeas$' '^pygobject$'
%pyproject_runtimedeps_metadata
%pyproject_builddeps_build

Requires: alterator-module-executor >= 0.1.29
Requires: alterator-interface-service
Requires: alterator-entry >= 0.4.8
Requires: task-samba-dc
Requires: task-auth-ad-winbind
Requires: gpupdate
Requires: diag-domain-controller >= 0.6-alt1
Requires: alterator-service-chrony >= 0.6-alt1
Requires: samba-extension-laps-v2-schema >= 0.2-alt1
Requires: svsync >= 1.2-alt1
%description
Service for Samba AD management.

%package -n python3-module-alterator-service-samba-ad
summary: Python3 module for Samba AD service
Group: Development/Python3
Requires: python3-module-dbus
Requires: python3-module-pygobject3-nox
Requires: python3-module-augeas >= 1.2.0
Requires: libkrb5
Requires: systemd-analyze

%description -n python3-module-alterator-service-samba-ad
%summary.

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install
mkdir -p %buildroot%_alterator_datadir/services
mkdir -p %buildroot%_datadir/%name/schemas
mkdir -p %buildroot%_localstatedir/alterator/service/samba-ad
mkdir -p %buildroot%_localstatedir/alterator/service/samba-ad/config-backup

install -p -D -m755 %service %buildroot%_bindir/%service
install -p -D -m644 alterator/%service.backend %buildroot%_alterator_datadir/backends/%service.backend
install -p -D -m644 alterator/%service.service %buildroot%_alterator_datadir/services/%service.service
install -p -D -m644 alterator/%service.service %buildroot%_datadir/%name/%service.service
install -p -D -m644 schemas/%schema_name %buildroot%_datadir/%name/schemas/%schema_name
install -p -D -m644 %service.bash-completion \
     %buildroot%_datadir/bash-completion/completions/%service

%check
find ./alterator/ -type f -exec alterator-entry validate {} \+

%files
%_bindir/%service
%_alterator_datadir/backends/%service.backend
%_alterator_datadir/services/%service.service
%_datadir/bash-completion/completions/%service
%_datadir/%name/schemas/%schema_name
%_datadir/%name/%service.service
%_localstatedir/alterator/service/samba-ad/

%files -n python3-module-alterator-service-samba-ad
%dir %python3_sitelibdir/%module_name
%python3_sitelibdir/%module_name/*.py
%python3_sitelibdir/%module_name/__pycache__/
%python3_sitelibdir/%module_name/configuration/
%python3_sitelibdir/%module_name/core/
%python3_sitelibdir/%module_name/samba/
%python3_sitelibdir/%module_name/services/
%python3_sitelibdir/%{pyproject_distinfo %module_name}

%changelog
* Tue Dec 29 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.8-alt2
- Add requirement for svsync >= 1.2-alt1

* Mon Dec 28 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.8-alt1
- Wait for Winbind after restarting Samba (Closes: #61933)
- Restart sshd after applying the DC client policy (Closes: #61934)
- Preserve the SSH host principal in the DC keytab (Closes: #61935)
- Persist the AD search domain in openresolv configuration (Closes: #61849)
- Verify Deploy option order with alteratorctl 0.5.3 (Closes: #58771)
- Hide DC and domain identity fields in Configure (Closes: #58456)

* Fri Dec 25 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.7-alt2
- Fix requires

* Thu Dec 24 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.7-alt1
- Fix Configure fields and make DC client mode explicit
- Hide LAPSv2 setup once the schema is ready

* Mon Dec 14 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.6-alt1
- Prepare DNS and verify readiness on the first restored DC start
- Flush NetworkManager DNS before restoring resolv.conf
- Reload sshd after applying the DC client policy
- Expose deploy parameters to Samba pre-deployment diagnostics
- Filter Configure fields by current controller roles
- Separate DC, domain and forest functional level upgrades
- Group LAPS and SYSVOL status by role
- Persist the AD search domain in openresolv configuration

* Mon Nov 30 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.5-alt1
- Make domain backup database checks opt-in
- Restore original host configuration after domain recovery
- Defer BIND configuration validation to service startup
- Refuse SYSVOL sync from an empty policy tree
- Show live SYSVOL roles before configuration
- Render Samba AD service metadata on demand

* Thu Nov 19 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.4-alt1
- Defer BIND configuration validation to service startup
- Refuse SYSVOL sync from an empty policy tree
- Show live SYSVOL roles before configuration
- Render Samba AD service metadata on demand

* Wed Nov 11 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.3-alt1
- Format Kerberos configuration module
- Map D-Bus and Augeas runtime dependencies to ALT package names
- Handle systemd configuration and effective SYSVOL timer schedules
- Prepare and validate BIND include trees before replacing
  configuration
- Introduce guarded file IO and dedicated Samba, Kerberos and
  NSS editors
- Harden domain lifecycle, recovery and configuration contracts
- Manage systemd units synchronously through dbus-python
- Serve Info without collecting or persisting domain status
- Align runtime dependencies with Samba DC and LAPSv2 schema
- Preserve host settings across domain deployment and reset
- Track service integration guides and refresh the module map
- Align CLI version, completion and package metadata and remove
  stale code
- Keep functional-level metadata valid at the maximum supported level
- Sanitize all administrative passwords before atomically saving
  status
- Document LAPSv2 schema setup and role-aware parameter visibility
- Add explicit LAPSv2 schema preparation on the Schema Master
- Make repeated Configure preserve applied domain settings
- Allow overriding the SYSVOL receiver synchronization interval
- Refresh role-aware SYSVOL metadata before returning Info
- Accept new SSH source keys during SYSVOL setup
- Wait for domain NSS after restarting Samba
- Integrate DC client support into the main service
- Add sysvol sync support

* Thu Oct 29 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.2-alt1
- Add sysvol sync support

* Tue Oct 06 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8.1-alt1
- Restore DC client settings when configure explicitly disables
  the profile
- Add per-operation debug logging while preserving samba-tool output
- Declare DNS dependencies for join prerequisite checks
- Fix incorrect dns settings when used networkmanager
- Keep BIND forwarders when configure omits the parameter
- Preserve explicitly configured BIND access restrictions
- Reverse Samba DNS migration during configuration rollback
- Avoid exposing input values in validation errors
- Keep generated BIND logging outside the options block
- Check deployment state before stopping domain services
- Fail closed when Samba domain state cannot be read

* Fri Sep 04 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.8-alt1
- Set kerberos auth required. Disable NTLM auth in join function
- Change password getting method
- Remove undeloy state marker
- Move DC client setup to subpackage
- Hide realm and hostname in configure actions
- Disable run samba service if bind failed
- Fix server role leaking into configure parameters
- switch default auth method to kerberos
- Update readme
- Keep computer hostname lowercase
- Add setup for resolv.conf
- Add restore and backup functions
- The project has been rewritten in Python

* Fri Apr 17 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.7.10-alt1
- Refactor remove_sensitive_data to recursively strip sensitive
  fields from JSON input

* Mon Apr 13 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.7.9-alt1
- Enhance resolvconf configuration handling and improve network
  manager checks

* Thu Feb 26 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.7.8-alt1
- Fix function for getting netBios domain name
- Add optional parameter netBiosName
- Fix resources name. Add validation hint. Remove useless commets
- Change realm and netBios name from lower to upper case in status function
- Add automatic netbios domain name calculation
- Add dynamic update of available dns backend
- Remove the check whether the bind is installed from the main
  program
- Add separate var for configure domain functional level
- Add the ability to change the domain functional level
- Separate the output by domain and forest functional levels

* Thu Feb 26 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.7.8-alt1
- Fix function for getting netBios domain name
- Add optional parameter netBiosName
- Fix resources name. Add validation hint. Remove useless commets
- Change realm and netBios name from lower to upper case in status function
- Add automatic netbios domain name calculation
- Add dynamic update of available dns backend
- Remove the check whether the bind is installed from the main
  program
- Add separate var for configure domain functional level
- Add the ability to change the domain functional level
- Separate the output by domain and forest functional levels

* Tue Feb 10 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.7.7-alt1
- Disable shellcheck 2119 and 2120
- Add validation_hint

* Mon Feb 09 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.7.6-alt1
- Add Alterator file validation. Add shellcheck.
- Disable shellcheck rule 2034 and 2207 in completion file
- Add dependencies
- Add missed vars
- Remove unused files
- Move the alterator files to a separate folder
- Change resource names
- Add the ability to select available actions on a service
- Update version-check workflow (thx Maria Alexeeva)

* Thu Jan 29 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.7.5-alt1
- Change from fqdn to short name in get hostname function
- Fix incorrect netbios name in join function
- Fix exit status in status function
- Update gitignore
- Redirect stderr to stdout to handle exceptions correctly
- Add dependencies
- Fix incorrect dc name in join fucntion
- Add dynamic functional level enum update for 2012_R
- Add check current tag with Sisyphus (thx Maria Alexeeva)

* Mon Jan 26 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.7.4-alt1
- Add default value for use-rfc2307 parameter
- Fix incorrect device name in setup network manager

* Thu Jan 22 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.7.3-alt1
- Add Systemd resolved settings (Closes: #57497)
- Add Network Manager settings
- Fix typo
- Add disabling dnsstublistener and editing resolvconf.conf
- Fix incorrect path to smb.conf in get_forwarders_samba_internal function
- Fix enable unit function (Closes: 57494)
- Disable smb and nmb services (Closes: #57495)
- Fix domain controller name change when joining (Closes: #57498)
- Fix incorrect samba internal forwarders parsing (Closes: #57512)
- Add dinamic entry update
- Delete comment for name of domain controller
- Add array prefix for dns forwarders
- Disable shellcheck rule 1087
- Fix an incorrect hostname setting

* Thu Dec 25 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.7.2-alt1
- Fix other parsing errors
- Fix incorrect dns forwarders parsing (Closes: #57363)
- Fix grep error
- Add regexp for realm, netbios and hostname.
- Add force undeploy
- Add force deploy
- Remove incorrect resource from .service file
- Remove default name for realm, hostname and domain netbios name
- Fix enable_unit function
- Add the ability to change the hostname
- Fix Samba startup error before post diagnostics
- Change example description from uppercase to uppercase
- Edit name in service file

* Tue Dec 09 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.7.1-alt1
- Fix domain controller lookup error when joining a domain

* Mon Dec 08 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.7-alt1
- Rename start and stop functions
- Refactor main deploing function. Rename provision and join function
- Add configure method to main script
- Move utility functions to a separate file
- Add the ability to configure DNS backend
- Adapt .service for new enum subparameters
- Adapt status for new enum subparameters
- Fix for forwarders disappearing. Change path to bind settings.

* Fri Nov 28 2025 Kirill Sharov <sheriffkorov@altlinux.org> 0.6.1-alt1
- NMU: Add 'exit_status = true' for new version of executor

* Wed Nov 26 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.6-alt1
- Fix start, stop and restart function
- Fix status
- Hide bind settings prototype
- Set samba internal dns as default dns backend

* Tue Sep 30 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.5-alt1
- Add signals for start and stop methods
- Fix parsing of enum parameters
- Add internal parameters. Fix status function
- Fix starting service when bind not installed
- Remove unused function
- Add dynamic status
- Edit name in .service file
- fix: improve help text for NetBIOS name and backend store
  parameters (thx Oleg Chagaev)
- fix: add help comments for realm and site name parameters in
  Samba AD service (thx Oleg Chagaev)
- fix: update admin login description to use DC abbreviation
  consistently (thx Oleg Chagaev)
- fix: capitalize RFC 2307 in display names for consistency (thx Oleg Chagaev)
- Change exit code from 1 to 0 in status function
- Fix undeploy

* Fri Jul 25 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.4-alt1
- Add samba dc to requires
- Fix demote mode
- Fix join to domain
- Fix bind9 setup
- Add retval to prepare bind function
- Set dns backend selection as a required parameter
- Add the ability to select bind9 as a dns backend
- Add Kinit for demote dc controller
- Fix incorrect dns backend names

* Wed Jul 23 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.3.1-alt1
- Edit mode_value in dc provision function
- Change enum values. Edit service name
- Remove no_default_diag from service file
- Disable force deploy
- Change backend store selection logic
- Change read_stdin function

* Tue Jul 22 2025 Andrey Limachko <liannnix@altlinux.org> 0.3-alt1
- Move Samba AD service data to /var/lib/alterator/service.
- Rename service-samba-dc to service-samba-ad.
- Rename project to alterator-service-samba-ad.
- Fix URL in spec file.
- Add bind dns backend configuration. (thx Evgenii Sozonov)

* Mon Jul 14 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.2.3-alt1
- Add diag-domain-controller.
- Add return empty json if service is not deployed.

* Mon Jul 07 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.2.2-alt1
- Remove Stdout_string from backend file.
- Change default value of dns backend.
- Add hiding password when entering.
- Remove comments to some resources.

* Tue Jun 17 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.2.1-alt1
- Edit demote dc function. Add new steps.
- Edit service file. Add new var's for undeploy and configure methods.

* Mon Jun 16 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.2-alt1
- Fix parsing arguments. Add function for demote dc. Add force deploy.
- Add new var into service entry file.
- Edit doc.

* Tue Jan 28 2025 Evgenii Sozonov <arzdez@altlinux.org> 0.1-alt1
- Initial commit.
