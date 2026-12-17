async def know_no_fear(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        if self.planets_free_for_know_no_fear[chosen_planet]:
            primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                        self.action_object.position_of_actioned_card[1])
            primary_player.move_unit_to_planet(self.action_object.position_of_actioned_card[0],
                                               self.action_object.position_of_actioned_card[1], chosen_planet)
            self.planets_free_for_know_no_fear[chosen_planet] = False
            self.action_object.misc_counter -= 1
            if self.action_object.misc_counter > 0:
                self.action_object.chosen_first_card = False
                self.action_object.position_of_actioned_card = (-1, -1)
                await self.send_update_message(str(self.action_object.misc_counter) + " uses left of Know No Fear")
            else:
                primary_player.resolve_played_any_event()
                self.action_cleanup()
                self.planets_free_for_know_no_fear = [True, True, True, True, True, True, True]
