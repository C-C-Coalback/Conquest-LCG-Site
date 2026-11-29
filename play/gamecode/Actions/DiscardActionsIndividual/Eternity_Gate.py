async def eternity_gate(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard):
    if chosen_discard == int(primary_player.number):
        primary_player.move_to_top_of_discard(pos_discard)
    else:
        secondary_player.move_to_top_of_discard(pos_discard)
    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                self.action_object.position_of_actioned_card[1])
    self.action_cleanup()
