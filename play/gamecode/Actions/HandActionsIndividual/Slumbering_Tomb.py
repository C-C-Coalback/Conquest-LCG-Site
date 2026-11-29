async def slumbering_tomb(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    primary_player.discard_card_from_hand(int(game_update_string[2]))
    self.action_object.misc_counter += 1
    if self.action_object.misc_counter >= 2:
        primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                    self.action_object.position_of_actioned_card[1])
        self.action_cleanup()
