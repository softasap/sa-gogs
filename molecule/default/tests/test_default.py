import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_gogs_binary(host):
    gogs = host.run('/home/git/gogs/gogs --version')
    assert gogs.rc == 0
    assert 'Gogs version' in gogs.stdout
