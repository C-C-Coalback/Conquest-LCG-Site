async def ambush_platform(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if self.action_object.player_with_action == self.name_1:
        primary_player = self.p1
    else:
        primary_player = self.p2
    card = self.preloaded_find_card(primary_player.cards[int(game_update_string[2])])
    if card.get_card_type() == "Attachment" or card.get_ability() in ["Gun Drones", "Shadowsun's Stealth Cadre", "Escort Drone"]:
        if not card.get_limited() or primary_player.can_play_limited:
            primary_player.aiming_reticle_coords_hand_2 = int(game_update_string[2])
            primary_player.aiming_reticle_color = "blue"
            self.action_object.chosen_first_card = True
        else:
            await self.send_mistarget_message(primary_player.name_player, "Cannot Deploy Card",
                                              "Already played a Limited card.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Cannot Deploy Card",
                                          "Card cannot be deployed as an Attachment.")
