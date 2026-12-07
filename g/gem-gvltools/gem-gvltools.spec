%define        _unpackaged_files_terminate_build 1
%def_enable    check
%def_enable    doc
%define        gemname gvltools

Name:          gem-gvltools
Version:       0.5.0
Release:       alt1
Summary:       Set of GVL instrumentation tools
License:       MIT
Group:         Development/Ruby
Url:           https://github.com/Shopify/gvltools
Vcs:           https://github.com/Shopify/gvltools.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>

Source:        %name-%version.tar
BuildRequires(pre): rpm-build-ruby
%if_enabled check
BuildRequires: gem(minitest)
%endif

%description
A set of GVL instrumentation tools for Ruby: the time threads spend
waiting for the Global VM Lock and the number of waiting threads.

%package doc
Summary:       Set of GVL instrumentation tools documentation files
Group:         Development/Documentation
BuildArch:     noarch
Requires:      %name = %EVR

%description doc
Set of GVL instrumentation tools documentation files.

%prep
%setup

%build
%ruby_build

%install
%ruby_install

%check
ruby -I%buildroot%ruby_gemextdir -Ilib:test -e 'Dir.glob("test/**/test_*.rb").sort.each { |f| require_relative f }'

%files
%doc README.md CHANGELOG.md LICENSE.txt
%ruby_gemspec
%ruby_gemlibdir
%ruby_gemextdir

%if_enabled doc
%files doc
%doc README.md
%ruby_gemdocdir
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.0-alt1
- initial build for ALT Sisyphus
