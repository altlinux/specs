%define        _unpackaged_files_terminate_build 1
%def_enable    check
%def_disable   doc
%define        gemname version_sorter

Name:          gem-version-sorter
Version:       2.3.0
Release:       alt1
Summary:       Fast sorting of version strings
License:       MIT
Group:         Development/Ruby
Url:           https://github.com/defunkt/version_sorter
Vcs:           https://github.com/defunkt/version_sorter.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>

Source:        %name-%version.tar
BuildRequires(pre): rpm-build-ruby
%if_enabled check
BuildRequires: gem(test-unit)
%endif

%description
VersionSorter is a C extension that does fast sorting of large sets of
version strings.

%package doc
Summary:       Fast sorting of version strings documentation files
Group:         Development/Documentation
BuildArch:     noarch
Requires:      %name = %EVR

%description doc
Fast sorting of version strings documentation files.

%prep
%setup

%build
%ruby_build

%install
%ruby_install
# release and bootstrap scripts of the upstream repository (bundler, gem push)
rm -rv %buildroot%ruby_gemlibdir/script

%check
ruby -Ilib:ext/version_sorter -e 'require_relative "test/version_sorter_test"'

%files
%doc README.md LICENSE
%ruby_gemspec
%ruby_gemlibdir
%ruby_gemextdir

%if_enabled doc
%files doc
%doc README.md
%ruby_gemdocdir
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 2.3.0-alt1
- initial build for ALT Sisyphus
