import pytest

from src.libs.yuuz12_lib.apis import User
from src.libs.yuuz12_lib.apis.cave import Cave
from src.libs.yuuz12_lib.models import UserModel, CaveModel


@pytest.fixture
def user() -> User: return User()
@pytest.fixture
def cave() -> Cave: return Cave()


@pytest.mark.asyncio
async def test_user_get_info(user: User):
    await user.get_user_info(qq=2596307102)
    user_model: UserModel = user.model.user
    assert user_model.qq == 2596307102
    assert user_model.name == "Number_Sir"
    assert user_model.group == 52
    assert user_model.fst_email == "2596307102"


@pytest.mark.asyncio
async def test_cave_get(cave: Cave):
    await cave.get_cave()
    cave_model: CaveModel = cave.model.cave
    assert isinstance(cave_model.id, int)
    if cave_model.image is not None:
        assert cave_model.type == 1