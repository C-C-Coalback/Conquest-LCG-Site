async def steed_of_slaanesh(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not secondary_player.check_for_warlord(chosen_planet):
        if self.action_object.position_of_actioned_card[0] != chosen_planet:
            primary_player.move_unit_to_planet(self.action_object.position_of_actioned_card[0], self.action_object.position_of_actioned_card[1],
                                               chosen_planet)
            self.action_cleanup()
