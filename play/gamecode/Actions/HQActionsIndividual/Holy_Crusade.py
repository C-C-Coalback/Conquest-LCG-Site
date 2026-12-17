async def holy_crusade(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
            primary_player.increase_faith_given_pos(planet_pos, unit_pos, 1)
            self.action_object.misc_counter = self.action_object.misc_counter - 1
            if self.action_object.misc_counter < 1:
                primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                            self.action_object.position_of_actioned_card[1])
                self.action_cleanup()
