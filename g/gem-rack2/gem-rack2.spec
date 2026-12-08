%define _unpackaged_files_terminate_build 1
%def_enable check
%def_enable doc
%def_enable devel
%define gemname rack

Name:          gem-rack2
Version:       2.2.26
Release:       alt1
Summary:       Modular Ruby webserver interface (Rack 2)

License:       MIT
Group:         Development/Ruby
Url:           https://rack.github.io/
Vcs:           https://github.com/rack/rack.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>
BuildArch:     noarch

# Source-url: https://github.com/rack/rack.git
Source:        %name-%version.tar
BuildRequires(pre): rpm-macros-ruby
BuildRequires: rpm-build-ruby setup-rb rake
%if_enabled check
BuildRequires: gem(bundler)
BuildRequires: gem(minitest) >= 5
BuildRequires: gem(minitest-global_expectations)
BuildRequires: gem(minitest-sprint)
BuildRequires: gem(webrick)
BuildRequires: gem(psych)
BuildRequires: gem(rdoc)
%endif

# Use the current ALT test framework (as in gem-rack-session).
%ruby_use_gem_dependency minitest >= 5
# Match the parallel RPM name to the upstream gem for dependency generation.
%ruby_alias_names rack,rack2

%description
Rack provides a minimal, modular and adaptable interface for developing
web applications in Ruby. By wrapping HTTP requests and responses in
single method calls, it unifies the API for web servers, web frameworks
and middleware.

This package provides Rack 2 alongside the current Rack release for
applications that require the Rack 2 API, including GitLab.

%package doc
Summary:       Documentation for Rack 2
Group:         Development/Documentation
Requires:      %name = %EVR

%description doc
Reference documentation for the Rack 2 webserver interface.

%package devel
Summary:       Development files for Rack 2
Group:         Development/Ruby
Requires:      %name = %EVR

%description devel
Protocol specification for developing applications and middleware with
Rack 2.

%prep
%setup

%build
%ruby_build

%install
%ruby_install
# The unversioned command belongs to the current Rack/rackup package.
rm -v %buildroot%_bindir/rackup

%check
%ruby_test
%if_enabled check
ruby -Ilib:test -e 'Dir.glob("test/spec_*.rb").sort.each { |path| require_relative path }'
%endif

%files
%doc MIT-LICENSE README.rdoc CHANGELOG.md CONTRIBUTING.md
%ruby_gemspec
%ruby_gemlibdir

%if_enabled doc
%files doc
%ruby_gemdocdir
%endif

%if_enabled devel
%files devel
%doc SPEC.rdoc
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 2.2.26-alt1
- initial build for ALT (Rack 2 for GitLab).
