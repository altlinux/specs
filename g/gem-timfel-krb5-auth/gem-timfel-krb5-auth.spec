%define        _unpackaged_files_terminate_build 1
%def_enable    check
%def_enable    doc
%define        gemname timfel-krb5-auth

Name:          gem-timfel-krb5-auth
Version:       0.8.3
Release:       alt1
Summary:       Kerberos binding for Ruby
License:       LGPL-2.1-or-later
Group:         Development/Ruby
Url:           https://github.com/timfel/krb5-auth
Vcs:           https://github.com/timfel/krb5-auth.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>

Source:        %name-%version.tar
BuildRequires(pre): rpm-build-ruby
BuildRequires: libkrb5-devel
BuildRequires: libcom_err-devel
%if_enabled check
%endif

%description
Ruby bindings to the Kerberos 5 library: get initial credentials with a
password or a keytab, store, list and destroy them in a credentials cache.

%package doc
Summary:       Kerberos binding for Ruby documentation files
Group:         Development/Documentation
BuildArch:     noarch
Requires:      %name = %EVR

%description doc
Kerberos binding for Ruby documentation files.

%prep
%setup

%build
%ruby_build

%install
%ruby_install

%check
ruby -I%buildroot%ruby_gemextdir -e 'require "krb5_auth"; k = Krb5Auth::Krb5.new; abort "no binding" unless k.respond_to?(:get_init_creds_password)'

%files
%doc README COPYING
%ruby_gemspec
%ruby_gemlibdir
%ruby_gemextdir

%if_enabled doc
%files doc
%doc README
%ruby_gemdocdir
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 0.8.3-alt1
- initial build for ALT Sisyphus
