Name: python3-module-seafobj
Version: 13.0.30
Release: alt1

Summary: Seafile object storage access library

License: Apache-2.0
Group: Development/Python3
URL: https://github.com/haiwen/seafobj
# Source-url: https://github.com/haiwen/seafobj/archive/refs/tags/v%version-server.tar.gz
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-python3

# SQLAlchemy loads PyMySQL from the mysql+pymysql URL in seafobj/db.py.
Requires: python3(pymysql)

# Optional Ceph, S3 and OSS backends are imported only when selected.
# requests and lxml are used only by the S3 backend in objwrapper.s3.
%add_python3_req_skip rados boto3 botocore.exceptions oss2 requests lxml

%description
Python library for accessing Seafile object storage.

%prep
%setup

%build

%install
mkdir -p %buildroot%python3_sitelibdir
cp -a seafobj objwrapper %buildroot%python3_sitelibdir/

%files
%python3_sitelibdir/seafobj/
%python3_sitelibdir/objwrapper/

%changelog
* Sat Nov 28 2026 Vitaly Lipatov <lav@altlinux.ru> 13.0.30-alt1
- initial build for Sisyphus
