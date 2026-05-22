# Copyright 2017-2021 Manheim / Cox Automotive
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from typing import List
import logging
import c7n.filters  # noqa - used to fix a circular import error
from c7n.tags import DEFAULT_TAG

logger = logging.getLogger(__name__)


class NotifyOnlyPolicy:
    """
    This class converts a c7n policy to a "notify only" policy. See
    :ref:`policies.notify_only` for details.

    IMPORTANT: When making changes to this class, be SURE to update
    :ref:`policies.notify_only` in the documentation.
    """

    def __init__(self, policy: dict):
        """
        Initialize a NotifyOnlyPolicy.

        :param policy: the original policy
        :type policy: dict
        """
        self._original: dict = policy
        self._mark_for_op_tags: List[str] = []
        self._fixed: dict = self._process(self._original)

    def as_notify_only(self) -> dict:
        """
        Return the policy, converted to a notify-only version.

        :return: converted policy
        :rtype: dict
        """
        return self._fixed

    def _process(self, policy: dict) -> dict:
        """
        Return the given policy, converted to notify-only.

        :param policy: the original c7n policy
        :type policy: dict
        :return: policy, modified for notify-only mode
        :rtype: dict
        """
        pass

    def _fix_filters(self, filters: List) -> List:
        """
        Given a list of filters from a policy, update them for any tagging
        changes.

        :param filters: filters from policy, or a subset thereof
        :type filters: list
        :return: fixed filters
        :rtype: list
        """
        pass

    def _fix_comment(self, comment: str) -> str:
        """
        Convert a policy comment/comments/description to a notify only version,
        by prefixing it with the string "NOTIFY ONLY: ".

        :param comment: the original policy comment
        :type comment: str
        :return: the modified comment
        :rtype: str
        """
        pass

    def _fix_tags(self, tags: List[str]) -> List[str]:
        """
        Convert a policy tags list to a notify only version, by appending a
        ``notify-only`` tag to the list.

        :param tags: the original tags list
        :type tags: list
        :return: the modified list, with a notify-only tag appended
        :rtype: list
        """
        pass

    def _fix_actions(self, original: List) -> List:
        """
        Given a list of actions from a policy, return a new list of notify-only
        actions.

        * ``notify`` actions will be included unmodified
        * ``mark`` / ``tag`` actions will be passed through
          :py:meth:`~._fix_tag_action` and the result included
        * ``mark-for-op`` actions will be passed through
          :py:meth:`~._fix_mark_for_op_action` and the result included
        * ``remove-tag`` / ``unmark`` / ``untag`` actions will be passed through
          :py:meth:`~._fix_untag_action` and the result included
        * all other actions will be REMOVED

        :param original: original policy actions list
        :type original: list
        :return: new list of actions
        :rtype: list
        """
        pass

    def _fix_notify_action(self, item: dict) -> dict:
        """
        Fix a ``notify`` action for notify-only operation.

        If the ``violation_desc`` key is present, its value will be prefixed
        with ``NOTIFY ONLY: ``. If the ``action_desc`` key is present, its value
        will be prefixed with the string
        ``in the future (currently notify-only)``.

        :param item: the original action
        :type item: dict
        :return: the modified action
        :rtype: dict
        """
        pass

    def _fix_tag_action(self, item: dict) -> dict:
        """
        Fix a ``tag`` / ``mark`` action for notify-only operation.

        The string ``-notify-only`` will be appended to the ``tag`` item,
        ``key`` item, and/or every item in the ``tags`` list.

        If none of these values are set, the ``tag`` item will be set to the
        custodian ``DEFAULT_TAG``, suffixed with ``-notify-only``.

        :param item: the original action
        :type item: dict
        :return: the modified action
        :rtype: dict
        """
        pass

    def _fix_mark_for_op_action(self, item: dict) -> dict:
        """
        Fix a ``mark-for-op`` action for notify-only operation.

        The string ``notify-only`` will be appended to the tag name used.

        :param item: the original action
        :type item: dict
        :return: the modified action
        :rtype: dict
        """
        pass

    def _fix_untag_action(self, item: dict) -> dict:
        """
        Fix a ``remove-tag`` / ``unmark`` / ``untag`` action for notify-only
        operation.

        All tag names in the ``tags`` list will have ``-notify-only`` appended.

        :param item: the original action
        :type item: dict
        :return: the modified action
        :rtype: dict
        """
        pass
