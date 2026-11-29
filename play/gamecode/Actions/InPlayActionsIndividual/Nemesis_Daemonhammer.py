async def nemesis_daemonhammer(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if primary_player.spend_faith_given_pos(planet_pos, unit_pos, 1):
            self.action_object.misc_counter += 1
            if self.action_object.misc_counter > 2:
                primary_player.ready_given_pos(self.action_object.position_of_actioned_card[0], self.action_object.position_of_actioned_card[1])
                self.action_cleanup()
