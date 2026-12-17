async def hunter_gargoyles(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.infested_planets[chosen_planet]:
        primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                    self.action_object.position_of_actioned_card[1])
        primary_player.move_unit_to_planet(
            self.action_object.position_of_actioned_card[0], self.action_object.position_of_actioned_card[1], chosen_planet)
        self.mode = "Normal"
        self.action_object.action_chosen = ""
        self.action_object.player_with_action = ""
        if self.phase == "DEPLOY":
            self.player_with_deploy_turn = secondary_player.name_player
            self.number_with_deploy_turn = secondary_player.number
        self.action_object.position_of_actioned_card = (-1, -1)
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Planet is not infested.")
