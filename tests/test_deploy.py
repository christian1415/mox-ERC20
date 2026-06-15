from script.deploy import deploy, moccasin_main


def test_deploy_returns_contract():
    contract = deploy()
    assert contract.number() == 1


def test_moccasin_main_returns_contract():
    contract = moccasin_main()
    assert contract.number() == 1
