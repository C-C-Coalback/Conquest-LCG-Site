async def awakening_cavern(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.headquarters[unit_pos].get_is_unit():
            primary_player.ready_given_pos(planet_pos, unit_pos)
            primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                        self.action_object.position_of_actioned_card[1])
            self.action_cleanup()
            self.action_object.position_of_actioned_card = (-1, -1)
