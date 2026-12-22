%define _unpackaged_files_terminate_build 1

Name: pam_splitrole
Version: 0.1.1
Release: alt1

Summary: PAM module that splits a login name into a user name and SELinux role/level
Summary(ru_RU.UTF-8): Модуль PAM, разбивающий имя входа на имя пользователя и роль/уровень SELinux
License: GPLv2+
Group: System/Base

Source0: %name-%version.tar

BuildRequires(pre): rpm-macros-pam0
BuildRequires: rpm-build >= 0:4.0.4-alt55
BuildRequires: libpam0-devel

%set_pam_name %name

%description
pam_splitrole is a PAM auth module that splits the entered login
identifier of the form USERNAME[/role[:level]] into a base user name
and a role/level part. The base name is then set back as PAM_USER in
order to be used by the subsequent modules to authenticate it.  The
role and the level (prepended by 's') are passed via the
SELINUX_ROLE_REQUESTED and SELINUX_LEVEL_REQUESTED environment
variables (to be used by pam_selinux module via its 'env_params'
option).

%description -l ru_RU.UTF-8
pam_splitrole -- модуль PAM типа auth, который разбивает введённый
идентификатор входа вида USERNAME[/role[:level]] на базовое имя
пользователя и часть с ролью и уровнем. Затем базовое имя
устанавливается обратно в PAM_USER, чтобы его использовали
последующие модули для аутентификации. Роль и уровень (предваряемый
символом 's') передаются через переменные окружения
SELINUX_ROLE_REQUESTED и SELINUX_LEVEL_REQUESTED (для использования
модулем pam_selinux через опцию 'env_params').

%package -n %pam_name
Summary: PAM module that splits a login name into a user name and SELinux role/level
Summary(ru_RU.UTF-8): Модуль PAM, разбивающий имя входа на имя пользователя и роль/уровень SELinux
License: GPLv2+
Group: System/Base
Provides: %name = %version-%release

%description -n %pam_name
pam_splitrole is a PAM auth module that splits the entered login
identifier of the form USERNAME[/role[:level]] into a base user name
and a role/level part. The base name is then set back as PAM_USER in
order to be used by the subsequent modules to authenticate it.  The
role and the level (prepended by 's') are passed via the
SELINUX_ROLE_REQUESTED and SELINUX_LEVEL_REQUESTED environment
variables (to be used by pam_selinux module via its 'env_params'
option).

The separators, the default role/level and the role tokens are
configured in /etc/security/pam_splitrole.conf.

%description -n %pam_name -l ru_RU.UTF-8
pam_splitrole -- модуль PAM типа auth, который разбивает введённый
идентификатор входа вида USERNAME[/role[:level]] на базовое имя
пользователя и часть с ролью и уровнем. Затем базовое имя
устанавливается обратно в PAM_USER, чтобы его использовали
последующие модули для аутентификации. Роль и уровень (предваряемый
символом 's') передаются через переменные окружения
SELINUX_ROLE_REQUESTED и SELINUX_LEVEL_REQUESTED (для использования
модулем pam_selinux через опцию 'env_params').

Разделители, роль и уровень по умолчанию и токены роли настраиваются
в файле /etc/security/pam_splitrole.conf.

%prep
%setup

%build
%add_optflags %optflags_shared
%make_build

%check
%make_build check

%install
%makeinstall_std SECURITYDIR=%_pam_modules_dir SYSCONFDIR=%_sysconfdir/security PAMDIR=%_sysconfdir/pam.d MANDIR=%_mandir

%files -n %pam_name
%doc README.rus.md README.md
%_pam_modules_dir/pam_splitrole.so
%config(noreplace) %_sysconfdir/security/pam_splitrole.conf
%_mandir/man8/pam_splitrole.8*
%_mandir/ru/man8/pam_splitrole.8*

%changelog
* Tue Dec 22 2026 Paul Wolneykien <manowar@altlinux.org> 0.1.1-alt1
- Include the PAM example stack into the manual pages.

* Mon Dec 21 2026 Paul Wolneykien <manowar@altlinux.org> 0.1.0-alt1
- Initial build for Sisyphus.
