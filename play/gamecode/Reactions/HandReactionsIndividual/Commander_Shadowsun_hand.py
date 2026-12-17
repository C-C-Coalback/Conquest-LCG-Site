async def commander_shadowsun_hand(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    if not self.reactions_needing_resolving[0].chosen_first_card:
        hand_pos = int(game_update_string[2])
        card = self.preloaded_find_card(primary_player.cards[hand_pos])
        if (card.get_card_type() == "Attachment" and card.get_faction() == "Tau" and
                card.get_cost() < 3) or card.get_name() == "Shadowsun's Stealth Cadre":
            self.location_hand_attachment_shadowsun = hand_pos
            primary_player.aiming_reticle_coords_hand = hand_pos
            primary_player.aiming_reticle_color = "blue"
            self.reactions_needing_resolving[0].chosen_first_card = True
