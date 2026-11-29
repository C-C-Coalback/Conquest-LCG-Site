async def wildrider_squadron(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if abs(chosen_planet - self.action_object.position_of_actioned_card[0]) == 1:
        origin_planet, origin_pos = self.action_object.position_of_actioned_card
        primary_player.reset_aiming_reticle_in_play(origin_planet, origin_pos)
        primary_player.get_card_given_pos(origin_planet, origin_pos).set_once_per_phase_used(True)
        primary_player.move_unit_to_planet(origin_planet, origin_pos, chosen_planet)
        self.action_cleanup()
        self.action_object.position_of_actioned_card = (-1, -1)
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Wildrider Squadron can only move to adjacent planets.")
